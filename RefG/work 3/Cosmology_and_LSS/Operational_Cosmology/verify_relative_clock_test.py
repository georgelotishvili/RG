#!/usr/bin/env python3
"""Bounded scale/clock identifiability and covariance regressions for IJMPD.

Default: read the existing ledger, calculate checks in memory, and print results.
Only --write-artifacts writes relative_clock_test_summary.json beside this script.
The observational figure 4 belongs to fit_relative_clock_observations.py and is
never overwritten by these synthetic regression checks.

The curves and covariance examples are analytic/synthetic, not observations or a
forecast. The existing CC interval is only re-expressed at q=2, not refitted.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import math
from pathlib import Path
import platform

import numpy as np
import sympy as sp


OPERATION_ID = "IJMPD_R4_SCALE_CLOCK_IDENTIFIABILITY"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def coefficient_power(order: int) -> int:
    """m-body coefficient: [volume]^(m-1)/[time], m >= 1."""
    if order < 1 or int(order) != order:
        raise ValueError("Reaction order must be a positive integer")
    return 3 * order - 2


def clock_exponent(q: float, beta: float) -> float:
    if q <= 0:
        raise ValueError("This extension is restricted to constant q > 0")
    return 3.0 * beta / (q + 3.0)


def gls_clock(x: np.ndarray, y: np.ndarray, covariance: np.ndarray) -> dict:
    """Fit y=a-kappa*x with known log-covariance; analytically remove a.

    No reduced-chi-square rescaling is applied to the parameter variance.
    Logarithms of the dimensionful Q use the fixed unit 1 km/s/Mpc.
    """
    if x.shape != y.shape or covariance.shape != (x.size, x.size):
        raise ValueError("Inconsistent vector/covariance shapes")
    np.linalg.cholesky(covariance)
    one = np.ones_like(x)
    weight = np.linalg.solve(covariance, np.eye(x.size))
    weighted_one = weight @ one
    norm = float(one @ weighted_one)
    projection = weight - np.outer(weighted_one, weighted_one) / norm
    information = float(x @ projection @ x)
    if information <= 0:
        raise ValueError("Distinct redshifts are required to identify a slope")
    kappa = -float(x @ projection @ y) / information
    amplitude = float(weighted_one @ (y + kappa * x)) / norm
    residual = y - amplitude + kappa * x
    return {
        "kappa": kappa,
        "intercept": amplitude,
        "variance_kappa": 1.0 / information,
        "chi2": float(residual @ weight @ residual),
        "residual": residual,
        "projection": projection,
    }


def run_checks(ledger_path: Path) -> dict:
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    # Exact results are conditional on a conserved charge, A=a_F/p,
    # normalized n_F=p^q, and constant q>0 and beta_stel.
    A, p, q, n = sp.symbols("A p q n", positive=True)
    beta = sp.Symbol("beta", real=True)
    order = sp.Symbol("m", integer=True, positive=True)
    logp = -3 * sp.log(A) / (q + 3)
    loga = sp.log(A) + logp
    exact = {
        "charge_log_residual": sp.simplify(q * logp + 3 * loga),
        "aF_log_residual": sp.simplify(loga - q * sp.log(A) / (q + 3)),
        "n_op_log_residual": sp.simplify((q + 3) * logp + 3 * sp.log(A)),
        "q2_pressure_log_residual": sp.simplify(logp.subs(q, 2) + sp.Rational(3, 5) * sp.log(A)),
        "q2_aF_log_residual": sp.simplify(loga.subs(q, 2) - sp.Rational(2, 5) * sp.log(A)),
        "m_body_rate_clock_residual": sp.simplify(
            p ** (3 * (order - 1) + 1) * (n / p**3) ** (order - 1)
            / (p * n ** (order - 1)) - 1
        ),
    }
    kappa_sym = 3 * beta / (q + 3)
    gradient = sp.Matrix([sp.diff(kappa_sym, q), sp.diff(kappa_sym, beta)])
    fisher_shape = gradient * gradient.T
    exact["q_beta_fisher_determinant"] = sp.simplify(fisher_shape.det())
    exact["q_beta_null_direction_residual"] = sp.simplify(
        (gradient.T * sp.Matrix([q + 3, beta]))[0]
    )
    fisher_rank = fisher_shape.rank()

    rate_errors = []
    for m in range(1, 6):
        for pv in (.03, .7, 1.0, 12.0):
            coefficient, density = 1.3, .2
            proper = coefficient * density ** (m - 1)
            foundation = (coefficient * pv ** coefficient_power(m)
                          * (density / pv**3) ** (m - 1))
            rate_errors.append(abs(foundation / (pv * proper) - 1))

    # A synthetic JOINT covariance of [ln H_CC, ln(D_H/r_d)]. The nonzero
    # cross-channel block is intentional; it is not an empirical survey matrix.
    z = np.array([.1, .3, .6, 1.0, 1.8, 2.4])
    x = np.log1p(z)
    count = len(z)
    sigma = .03 + .004 * np.arange(count)
    separation = np.abs(np.arange(count)[:, None] - np.arange(count)[None, :])
    covariance = (np.diag(sigma**2) + .02**2 * np.ones((count, count))
                  + .01**2 * .6**separation)
    joint = np.block([[.7 * covariance, .05 * covariance],
                      [.05 * covariance, .2 * covariance]])
    log_product_map = np.hstack([np.eye(count), np.eye(count)])
    combined = log_product_map @ joint @ log_product_map.T
    covariance_residual = float(np.max(np.abs(combined - covariance)))

    c0_km_s = 299792.458
    rd_reference = float(ledger["bao_cmb_lss_summary"]["rd_numerical_Mpc"])
    injected_kappas = [-.2, 0.0, .15, .6]
    h0_values = [40.0, 67.36, 90.0]
    rd_values = [110.0, rd_reference, 190.0]
    shape_values = [.2, .3, .45]
    positive_profiles = [np.sqrt(shape * (1 + z)**3 + 1 - shape) for shape in shape_values]
    # Algebraic stress fixtures, not proposed cosmological expansion histories:
    positive_profiles += [np.exp(.18*z), 1+.25*z+.07*np.sin(2*z), 1/(1+.2*z)]
    recovery_errors = []
    pair_identity_errors = []
    for kappa in injected_kappas:
        for h0 in h0_values:
            for rd in rd_values:
                for expansion_profile in positive_profiles:
                    h_geom = h0 * expansion_profile
                    h_cc = h_geom * (1 + z)**(-kappa)
                    radial_bao = c0_km_s / (h_geom * rd)
                    product = h_cc * radial_bao
                    y = np.log(product)
                    recovery_errors.append(abs(gls_clock(x, y, combined)["kappa"] - kappa))
                    expected_ratio = ((1 + z) / (1 + z[0]))**(-kappa)
                    pair_identity_errors.append(float(np.max(np.abs(product / product[0] - expected_ratio))))

    calibration_errors = []
    for h_cal in [.5, 1.0, 2.7]:
        for bao_cal in [.6, 1.0, 3.0]:
            y = 6.0 - .15 * x + math.log(h_cal * bao_cal)
            calibration_errors.append(abs(gls_clock(x, y, combined)["kappa"] - .15))

    # A fixed perturbation is a numerical fixture, not a random realization of
    # observations. It prevents the covariance tests being merely noiseless fits.
    perturbation = np.array([.01, -.02, .015, 0.0, -.005, .007])
    y_fixture = 6.0 - .15 * x + perturbation
    fit = gls_clock(x, y_fixture, combined)
    weight = np.linalg.solve(combined, np.eye(count))
    design = np.column_stack([np.ones(count), -x])
    direct = np.linalg.solve(design.T @ weight @ design, design.T @ weight @ y_fixture)
    direct_parameter_covariance = np.linalg.solve(design.T @ weight @ design, np.eye(2))
    direct_variance_relative_error = abs(float(direct_parameter_covariance[1, 1]) / fit["variance_kappa"] - 1)

    # Independent basis of N-1 ratios to the first bin, INCLUDING shared pivot.
    difference = np.zeros((count - 1, count))
    difference[:, 0] = -1.0
    difference[np.arange(count - 1), np.arange(1, count)] = 1.0
    ratio_covariance = difference @ combined @ difference.T
    dx, dy = difference @ x, difference @ y_fixture
    ratio_weight = np.linalg.solve(ratio_covariance, np.eye(count - 1))
    ratio_information = float(dx @ ratio_weight @ dx)
    ratio_kappa = -float(dx @ ratio_weight @ dy) / ratio_information
    ratio_projection = difference.T @ ratio_weight @ difference
    projection_relative_error = float(np.max(np.abs(ratio_projection - fit["projection"]))
                                      / np.max(np.abs(fit["projection"])))
    diagonal_ratio_sigma = float(1 / np.sqrt(dx @ np.diag(1 / np.diag(ratio_covariance)) @ dx))
    pairs = np.array([np.eye(count)[i] - np.eye(count)[j]
                      for i in range(count) for j in range(i)])
    pair_covariance_rank = int(np.linalg.matrix_rank(pairs @ combined @ pairs.T))

    # Unknown redshift-independent log-amplitude variance must disappear after
    # marginalizing the intercept. Redshift-dependent errors do not disappear.
    fit_cal = gls_clock(x, y_fixture, combined + .7**2 * np.ones((count, count)))
    calibration_covariance_relative_error = float(
        np.max(np.abs(fit_cal["projection"] - fit["projection"])) / np.max(np.abs(fit["projection"]))
    )
    curved_y = 6.0 - .15 * x + .15 * x**2
    curved_fit = gls_clock(x, curved_y, combined)
    quadratic_design = np.column_stack([np.ones(count), -x, x*x])
    quadratic_fit = np.linalg.solve(quadratic_design.T @ weight @ quadratic_design,
                                    quadratic_design.T @ weight @ curved_y)
    quadratic_error = float(np.max(np.abs(curved_y - quadratic_design @ quadratic_fit)))
    curved_residual = float(np.max(np.abs(curved_fit["residual"])))

    # Independent numerical route: Cholesky-whiten the observations, then use
    # least squares rather than the projected normal-equation implementation.
    # Seeded random SPD fixtures test algorithms, NOT confidence-interval coverage.
    rng = np.random.default_rng(20261028)
    whitened_slope_errors, whitened_variance_errors = [], []
    for sample_size in (3, 6, 12):
        for _ in range(10):
            trial_x = np.sort(rng.uniform(.02, 1.4, sample_size))
            random_matrix = rng.normal(size=(sample_size, sample_size))
            trial_covariance = .002 * (random_matrix @ random_matrix.T + np.eye(sample_size))
            trial_y = 2.1 - .17 * trial_x + rng.normal(0, .01, sample_size)
            projected_fit = gls_clock(trial_x, trial_y, trial_covariance)
            cholesky = np.linalg.cholesky(trial_covariance)
            whitened_design = np.linalg.solve(cholesky, np.column_stack([np.ones(sample_size), -trial_x]))
            whitened_y = np.linalg.solve(cholesky, trial_y)
            independent_fit = np.linalg.lstsq(whitened_design, whitened_y, rcond=None)[0]
            independent_variance = np.linalg.inv(whitened_design.T @ whitened_design)[1, 1]
            whitened_slope_errors.append(abs(projected_fit["kappa"] - independent_fit[1]))
            whitened_variance_errors.append(abs(projected_fit["variance_kappa"] / independent_variance - 1))

    cc = ledger["chronometry_and_jwst_summary"]["cosmic_chronometer_test"]
    cc_mapping = {
        "q_fixed": 2.0,
        "kappa_best": clock_exponent(2, cc["beta_lowz_best"]),
        "kappa_1sigma_plus": clock_exponent(2, cc["beta_lowz_1sigma_plus"]),
        "kappa_1sigma_minus": clock_exponent(2, cc["beta_lowz_1sigma_minus"]),
        "kappa_95_low": clock_exponent(2, cc["beta_lowz_95cl_low"]),
        "kappa_95_high": clock_exponent(2, cc["beta_lowz_95cl_high"]),
        "scope": "Only a change of parameter in the existing fixed-cosmology diagonal CC benchmark; NOT a new CC-BAO fit",
    }
    checks = {
        "C01_generalized_charge_and_scale_identities": all(exact[k] == 0 for k in (
            "charge_log_residual", "aF_log_residual", "n_op_log_residual", "q2_pressure_log_residual", "q2_aF_log_residual")),
        "C02_arbitrary_m_body_clock_identity": exact["m_body_rate_clock_residual"] == 0,
        "C03_rank_one_q_beta_identifiability": fisher_rank == 1 and exact["q_beta_fisher_determinant"] == 0 and exact["q_beta_null_direction_residual"] == 0,
        "C04_finite_m_body_conversion_regression": max(rate_errors) < 2e-14,
        "C05_noiseless_background_ruler_and_calibration_recovery": max(recovery_errors + calibration_errors + pair_identity_errors) < 1e-12 and all(np.all(profile > 0) for profile in positive_profiles),
        "C06_GLS_matches_direct_two_parameter_solution": abs(fit["kappa"] - direct[1]) < 1e-12 and abs(fit["intercept"] - direct[0]) < 1e-12 and direct_variance_relative_error < 1e-12,
        "C07_full_covariance_reference_ratios_match_GLS": abs(ratio_kappa - fit["kappa"]) < 1e-12 and projection_relative_error < 1e-12,
        "C08_cross_channel_log_covariance_propagation": covariance_residual < 1e-16 and np.min(np.linalg.eigvalsh(joint)) > 0,
        "C09_all_pair_ratios_have_only_N_minus_1_rank": pair_covariance_rank == count - 1,
        "C10_nonconstant_clock_is_not_exact_constant_slope": curved_residual > 1e-4 and quadratic_error < 1e-12,
        "C11_existing_CC_interval_is_only_parameter_transform": all(abs(cc_mapping[out] - .6 * cc[key]) < 1e-15 for out, key in (
            ("kappa_best", "beta_lowz_best"), ("kappa_1sigma_plus", "beta_lowz_1sigma_plus"),
            ("kappa_1sigma_minus", "beta_lowz_1sigma_minus"), ("kappa_95_low", "beta_lowz_95cl_low"),
            ("kappa_95_high", "beta_lowz_95cl_high"))),
        "C12_common_amplitude_covariance_is_projected_out": calibration_covariance_relative_error < 1e-11,
        "C13_seeded_SPD_Cholesky_lstsq_independent_regression": max(whitened_slope_errors) < 1e-10 and max(whitened_variance_errors) < 1e-10,
    }
    checks = {key: bool(value) for key, value in checks.items()}
    return {
        "operation_id": OPERATION_ID,
        "status": "PASS" if all(checks.values()) else "FAIL",
        "passed_checks": sum(checks.values()), "total_checks": len(checks),
        "checks": checks,
        "scientific_scope": {
            "assumptions": "Constant q>0 and beta_stel, n_F=p^q, conserved charge, common coframe, matched redshifts, same operational H in CC and radial geometry",
            "identifiable_parameter": "kappa=3 beta_stel/(q+3); q and beta are not separately identified",
            "calibration": "Q retains c0/r_d; normalization or intercept marginalization removes only redshift-independent amplitude",
            "covariance": "C_logQ=C_logH+C_logB+C_HB+C_HB^T. Raw-variable Jacobian propagation is only a small-error approximation; a real fit must use its valid likelihood",
            "data_boundary": "This verifier contains synthetic/analytic recovery tests only. The separate fit_relative_clock_observations.py owns the observed CC-BAO analysis and figure 4. Existing RSD covariance is NOT used as BAO covariance",
            "negative_control": "Nonconstant slope fails exact constant-kappa representation; no statistical exclusion significance is asserted",
            "m_body_scope": "Per-particle reaction rates and dimensionless collision terms, not the entire expanding-density continuity equation",
        },
        "symbolic_residuals": {key: str(value) for key, value in exact.items()},
        "fisher_rank": int(fisher_rank),
        "synthetic_inputs": {
            "redshifts": z.tolist(), "injected_kappas": injected_kappas,
            "H0_values_km_s_Mpc": h0_values, "rd_values_Mpc": rd_values,
            "H_shape_values": shape_values, "H_shape_formula": "H0 sqrt(s (1+z)^3+1-s)",
            "additional_positive_H_over_H0_profiles": ["exp(0.18 z)", "1+0.25 z+0.07 sin(2z)", "1/(1+0.2 z)"],
            "H_constant_calibrations": [.5, 1.0, 2.7], "BAO_constant_calibrations": [.6, 1.0, 3.0],
            "joint_log_channel_covariance": joint.tolist(), "log_product_covariance": combined.tolist(),
            "fixture_log_perturbation": perturbation.tolist(),
            "fixture_injected_kappa": .15,
            "fixture_uncertainty_scope": "Covariance-propagated synthetic uncertainty only; no Monte Carlo coverage test or observational forecast",
            "independent_GLS_regression": {"seed": 20261028, "sample_sizes": [3, 6, 12], "cases_per_size": 10,
                                           "method": "Cholesky whitening then numpy.linalg.lstsq; inverse whitened information for variance"},
        },
        "numerical_results": {
            "m_body_rate_max_relative_error": max(rate_errors),
            "noiseless_cases": len(recovery_errors), "max_kappa_recovery_error": max(recovery_errors),
            "constant_calibration_cases": len(calibration_errors), "max_constant_calibration_error": max(calibration_errors),
            "max_normalized_product_error": max(pair_identity_errors),
            "GLS_fixture_kappa": fit["kappa"], "direct_fixture_kappa": float(direct[1]), "ratio_fixture_kappa": ratio_kappa,
            "direct_parameter_variance_relative_error": direct_variance_relative_error,
            "reference_projection_relative_error": projection_relative_error,
            "sigma_kappa_full_covariance_fixture": math.sqrt(fit["variance_kappa"]),
            "sigma_kappa_wrong_diagonal_ratios_fixture": diagonal_ratio_sigma,
            "number_of_all_pair_ratios": len(pairs), "all_pair_covariance_rank": pair_covariance_rank,
            "common_calibration_covariance_projection_relative_error": calibration_covariance_relative_error,
            "nonconstant_clock_max_log_residual": curved_residual,
            "quadratic_clock_max_log_residual": quadratic_error,
            "independent_GLS_SPD_cases": len(whitened_slope_errors),
            "independent_GLS_max_kappa_difference": max(whitened_slope_errors),
            "independent_GLS_max_variance_relative_difference": max(whitened_variance_errors),
        },
        "existing_CC_parameter_mapping": cc_mapping,
        "figure_ownership": "No figure is written by this verifier; figure 4 is generated by fit_relative_clock_observations.py",
        "source_ledger": ledger_path.name, "source_ledger_sha256": sha256(ledger_path),
        "script_sha256": sha256(Path(__file__).resolve()),
        "runtime_versions": {"python": platform.python_version(), "numpy": np.__version__,
                             "sympy": sp.__version__, "matplotlib": importlib.metadata.version("matplotlib")},
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-artifacts", action="store_true", help="Write the synthetic-check JSON summary only; never replace observational figure 4")
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent
    result = run_checks(folder / "verification_summary.json")
    print(f"[{OPERATION_ID}] {result['status']} ({result['passed_checks']}/{result['total_checks']})")
    print(json.dumps(result["numerical_results"], indent=2))
    print(json.dumps(result["existing_CC_parameter_mapping"], indent=2))
    if result["status"] != "PASS":
        print(json.dumps(result["checks"], indent=2))
        return 1
    if args.write_artifacts:
        (folder / "relative_clock_test_summary.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print("Wrote relative_clock_test_summary.json; observational figure 4 untouched")
    else:
        print("Read-only run: no artifacts written.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
