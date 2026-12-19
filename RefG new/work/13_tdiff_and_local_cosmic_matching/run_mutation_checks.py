"""Reproduce twenty-one Module 13 negative controls entirely in memory.

Run with python -B -X utf8 -W error run_mutation_checks.py. Each unmodified
script must pass. Each change must fail at the specified assertion or
symbolic zero check. The script never writes the changed source to disk.
"""

import io
import traceback
from contextlib import redirect_stdout
from pathlib import Path
from typing import NamedTuple


class Mutation(NamedTuple):
    label: str
    original: str
    replacement: str
    expected_check: str


CHECKS = {
    "test2_local_cosmic_matching_v6_and_tdiff.py": [
        Mutation("force zero radial speed on the cold critical exterior",
                 "v_radial = 2/np.sqrt(y*(y+2))", "v_radial = 0.",
                 "assert np.isclose(flux_acc, 4., rtol=1e-13, atol=0.)"),
        Mutation("drop the energy per unit shift current",
                 "M4 * np.sqrt(1.0 + b) * flux", "M4 * flux",
                 "assert np.isclose(bh_mass_rate(1, 1, b, critical_flux) / (4 * np.pi * c_SI),"),
        Mutation("apply the 200 eV mass-rate ceiling at 8.5 eV",
                 "if phi > phi_c:", "if phi > phi_c * (200 / M_sub_eV)**4:",
                 "assert M_sub_eV in (200.0, 1e3) and delta < 4 / 27"),
    ],
    "test3_coupled_selfgravity_and_observables.py": [
        Mutation("omit one power of the incident speed from the solar budget",
                 "mass_through*(v_inf_sun/speeds)**3", "mass_through*(v_inf_sun/speeds)**2",
                 "np.testing.assert_allclose(mass_pass, solar_throughput(speeds), rtol=1e-13, atol=0)"),
        Mutation("drop one radial factor from the Mars precession kernel",
                 "x**3 * profile_ratio(a_mars*x, k, R)", "x**2 * profile_ratio(a_mars*x, k, R)",
                 "assert np.allclose([rate_E, rate_f], rate_kernel, rtol=1e-10, atol=0.0)"),
    ],
    "test4_vacuum_transport_and_geometry.py": [
        Mutation("identify growth along a moving marginal sphere with the fixed-radius derivative",
                 "horizon_rate = m_vh/(1 - 2*m_rh)", "horizon_rate = m_vh",
                 "zero(sp.diff(horizon_constraint, v).subs(sp.diff(r_h, v), 2*horizon_rate))"),
        Mutation("mistake a nonzero constant modulus for the vacuum",
                 "frozen_empty = -mass_term", "frozen_empty = 0.",
                 "assert math.isclose(frozen_empty, -1.80899291, rel_tol=1e-8)"),
        Mutation("omit compression along the PG characteristics",
                 "amplitude = (ri / R)**sp.Rational(3, 2)", "amplitude = 1",
                 "zero(sp.diff(R**2 * perturbation, T) - sp.diff(R**2 * speed * perturbation, R))"),
        Mutation("omit modulus transport from the stress tensor",
                 "grad_theta.T + grad_phi * grad_phi.T + L * null_block", "grad_theta.T + L * null_block",
                 "zero(flux - (sp.exp(-psi) * (px * tv**2 + hv**2) + F * (px * tr * tv + hr * hv)))"),
    ],
    "test5_mass_history_and_m87.py": [
        Mutation("freeze the critical rate while exhausting a growing hole's stock",
                 "supply = state[0]**2", "supply = 1.",
                 "close(active_time, exposure_limit)"),
        Mutation("ignore the initial inventory when counting refills",
                 "refill_to_double = m87 - stock_i", "refill_to_double = m87",
                 "assert 3 < equivalents < 4"),
        Mutation("erase the nonzero outer term from the conserved-current bound",
                 "bound = (1 - d)*base + (h - d)*edge_weight", "bound = (1 - d)*base",
                 "close(bound, integrated)"),
        Mutation("drop kinetic support from the moving shell comparison",
                 "reduced = z/sqrt(1 + cap**2/2)", "reduced = z",
                 "close(result, numerical)"),
        Mutation("hold the initial critical rate constant in the mass history",
                 "return state**2", "return state**0",
                 "close(initial_ratio, 1/(1+exposure))"),
        Mutation("replace the forward doubling condition by the pole condition",
                 "limit = 1/(2*m87*comparison)", "limit = 1/(m87*comparison)",
                 "close(eta/lambda_max, 8*pi*G**2*m87*comparison*rho_trial/speed**3)"),
        Mutation("count the modulus force enhancement as extra stellar dynamical mass",
                 "floor = (2*z/denom - 1)/beta", "floor = 2*z/denom - 1",
                 "close(floor, 2*(inner/rsg)**2*direct)"),
    ],
    "test6_finite_branches_and_radial_evolution.py": [
        Mutation("supply the outgoing acoustic amplitude as incoming data",
                 "incoming = (pt + (B*pt+C*pr)/disc)/2", "incoming = (pt - (B*pt+C*pr)/disc)/2",
                 "assert sp.simplify(outer_work - weight*disc*(incoming**2-outgoing**2)) == 0"),
        Mutation("accept a second stationary point outside the physical domain",
                 "if offset <= float(b_star):", "if 1 + 36*offset*(1 + offset) < 0:",
                 "assert 6 < local_min < float(turn) < local_max < -2/offset"),
        Mutation("reverse the perturbation self-gravity term",
                 "2/s**2 - z**2 - lam/background(s)", "2/s**2 + z**2 - lam/background(s)",
                 "close([lower, lam, period/yr], [4.754213335, 6.89145374334, 323264.87346], 1e-8)"),
        Mutation("reverse the acoustic energy flux at the sonic surface",
                 "B = -2*coeff/((y+2)*f)", "B = 2*coeff/((y+2)*f)",
                 "assert B.subs(y, 6) == 3 and C.subs(y, 6) == 0"),
    ],
    "verify_M13.py": [
        Mutation("double the comparison density in the fluid equation of state",
                 "rho_B = rho_star / 4", "rho_B = rho_star / 2",
                 "assert sp.simplify(energy - 3*pressure - 4*sp.sqrt(rho_B*pressure)) == 0"),
    ],
}


def run_script(path, source):
    code = compile(source, str(path), "exec", dont_inherit=True)
    with redirect_stdout(io.StringIO()):
        exec(code, {"__name__": "__main__", "__file__": str(path)})


def check_mutation(path, source, case):
    if source.count(case.original) != 1:
        raise RuntimeError(f"{path.name} has no unique mutation site for {case.label}")
    changed = source.replace(case.original, case.replacement, 1)
    # Look up the check by text so unrelated line shifts are harmless.
    source_lines = changed.splitlines()
    lines = [i for i, line in enumerate(source_lines, 1)
             if line.strip() == case.expected_check]
    if len(lines) != 1:
        raise RuntimeError(f"{path.name} has no unique check for {case.label}")
    try:
        run_script(path, changed)
    except AssertionError as exc:
        frames = traceback.extract_tb(exc.__traceback__)
        # test4 shares one residual assertion. Its caller identifies the
        # exact equation that failed, even when other equations use zero().
        if case.expected_check.startswith(("close(", "np.testing.")):
            # NumPy's assertion helper adds frames of its own.
            frames = [f for f in frames if f.filename == str(path)]
        if case.expected_check.startswith("close("):
            if not frames or frames[-1].name != "close":
                raise
            frames.pop()
        if case.expected_check.startswith("zero("):
            helper = frames.pop()
            if (helper.filename != str(path) or helper.name != "zero"
                    or source_lines[helper.lineno - 1].strip() != "assert residual == 0, residual"):
                raise
        if not frames:
            raise
        frame = frames[-1]
        if frame.filename != str(path) or frame.lineno != lines[0]:
            raise
        print(f"[PASS] {case.label} detected at {path.name}:{frame.lineno}")
    else:
        raise AssertionError(f"Mutation escaped detection in {path.name}: {case.label}")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep the tested assertions active.")
    root = Path(__file__).resolve().parent
    count = 0
    for filename, cases in CHECKS.items():
        path = root / filename
        source = path.read_text(encoding="utf-8")
        run_script(path, source)
        for case in cases:
            check_mutation(path, source, case)
            count += 1
    if count != 21:
        raise RuntimeError(f"Expected twenty-one mutation checks, ran {count}")
    print(f"Module 13 mutation checks passed: {count}/21")


if __name__ == "__main__":
    main()
