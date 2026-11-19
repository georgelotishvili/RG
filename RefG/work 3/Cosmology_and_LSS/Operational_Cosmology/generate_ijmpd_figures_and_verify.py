#!/usr/bin/env python3
"""
generate_ijmpd_figures_and_verify.py
====================================
Standalone symbolic and numerical verification and vector-figure generation suite
for the manuscript:
  "Two-Measure Coframe Cosmology in Shift-Symmetric k-Essence:
   BBN Clock Invariance, Acoustic-Growth Closure, and Cosmic-Chronometer Bounds"
  (Target Journal: International Journal of Modern Physics D, World Scientific)

This script performs:
  1. Exact SymPy symbolic proofs of:
     - Proposition 1: Single-driver causal lock A = a_F / p, A-only rescaling
       non-identifiability under R_lambda: (a_F, p, P_F) -> (lambda a_F, lambda p, lambda^2 P_F),
       mechanical energy-stress interface Pi_F = -dE_F/dV_F and bulk modulus K_Pi
       with exact n -> 3 logarithmic critical limit, and unique scale reconstruction
       a_F = A^(2/5), p = A^(-3/5), eta_F = A^(-6/5) from Noether phase-charge
       conservation Q_C / Q_{C,0} = eta_F a_F^3 = 1.
     - Proposition 2: One-charge two-measure volume Jacobian nHat_{C,op}(A) = p(A)^3 nHat_{C,F}(A) = A^(-3),
       uniqueness of the vacuum-free cold infrared phase branch rho_C = mu_{C,0} n_{C,op}
       (p_C = 0, c_{s,C}^2 = 0, sigma_C = 0), linear scalar perturbation equivalence to
       pressureless dust on the operational FLRW metric, and exact Friedmann pullback
       (25/4)(a_F'/a_F)^2 = (25/4) a_F (da_F/dt)^2 = H_{A0}^2 E(a_F^(5/2))^2 with
       matter-era operational-to-foundation age ratio Delta_tau_mat / Delta_t_mat = (7/5) p(A).
     - Proposition 3: Primordial nucleosynthesis (BBN) coframe clock invariance
       d/dp(A) [dX_n / dA] == 0 and zero extra dark radiation (Delta N_eff == 0).
     - Proposition 4: Exact closed-form analytical logarithmic comoving sound horizon
       r_s^(analyt)(A) (differentiating back to the exact sound-horizon integrand with
       zero symbolic residual), exact Gauss hypergeometric growth-index series
       gamma(Omega_m) = 6/11 + (15/2057)(1 - Omega_m) + O((1 - Omega_m)^2), and
       exact matter-era parametrized chronometer scaling tau_eff^(mat)(z; beta) / Delta_tau^(mat)(z)
       = [5 / (5 - 2*beta)] (1 + z)^(3*beta/5).

  2. High-precision SciPy numerical verification of:
     - Born 3-channel weak freeze-out and a declared reduced deuterium-destruction
       prescription, as kinetic/coframe diagnostics, NOT precision abundance predictions.
     - Recombination and drag-epoch sound horizons (analytic versus numerical
       quadrature), CMB acoustic scale, first three
       acoustic peak estimates from the full Doran-Lilley fitting formulas, and BAO
       distance ratios D_M/r_d, D_H/r_d, D_V/r_d.
     - Sub-horizon linear perturbation growth D_+(A) (DOP853 ODE vs. 2F1 hypergeometric vs.
       Heath integral) and a covariance-qualified RSD f*sigma_8(z) diagnostic.
     - Operational proper age Delta_tau(z), foundation coordinate age Delta_t(z), and
       beta-parametrized stellar-assembly clock age tau_eff(z; beta) across JWST high-z
       benchmarks (z in [6, 20], including JADES-GS-z14-0 at z = 14.32), independently
       of the diagonal low-z stellar chronometer diagnostic (z in [0.07, 1.965]).
     - Four explicit negative mutation / falsification controls.

  3. Publication-grade vector PDF figures:
     - fig1_scale_jacobian_and_bbn.pdf
     - fig2_sound_horizon_bao_and_growth.pdf
     - fig3_jwst_process_time_and_chronometers.pdf
"""

from __future__ import annotations

import hashlib
import json
import math
import platform
from pathlib import Path
from typing import Any, Dict, List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.integrate import quad, solve_ivp, trapezoid
from scipy.special import hyp2f1
import sympy as sp


# ============================================================================
# Physical & Cosmological Constants (CODATA 2022, Planck 2018, PDG 2024)
# ============================================================================
C0_M_S = 299792458.0
C0_KM_S = 299792.458
KB_J_K = 1.380649e-23
HBAR_J_S = 1.054571817e-34
G_SI = 6.67430e-11
MPC_M = 3.0856775814913673e22
MPC_KM = 3.0856775814913673e19
JULIAN_YEAR_S = 365.25 * 86400.0
GYR_S = 1.0e9 * JULIAN_YEAR_S

# Planck 2018 TT,TE,EE+lowE+lensing base fiducial parameters (A&A 641, A6, 2020)
T_CMB0_K = 2.7255
N_EFF_REL = 3.044
OMEGA_B_H2 = 0.02237
OMEGA_C_H2 = 0.12000
OMEGA_NU_H2 = 0.0006442
H_LITTLE = 0.6736
H0_KM_S_MPC = 100.0 * H_LITTLE
H0_S_INV = (H0_KM_S_MPC * 1.0e3) / MPC_M
H0_INV_GYR = 1.0 / (H0_S_INV * GYR_S)
SIGMA8_0 = 0.8111
N_S = 0.9649

# Nuclear / BBN constants (PDG 2024)
M_E_MEV = 0.51099895000
Q_NP_MEV = 1.29333236
B_DEUT_MEV = 2.224573
TAU_N_BOTTLE_S = 877.75  # UCN measurement quoted by PDG 2024; an input, not a prediction
TAU_N_PDG_S = 878.4
RC_SCAT_CORR = 1.0  # Born rates only; no precision radiative/Coulomb correction claimed
Q0_RATIO = Q_NP_MEV / M_E_MEV
MEV_IN_KELVIN = 1.160451812e10
T_CMB0_MEV = T_CMB0_K / MEV_IN_KELVIN
HBAR_MEV_S = 6.582119569e-22
M_PL_MEV = 1.220890e22


def sha256_of_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ============================================================================
# Section 1: Symbolic Verification of Propositions 1-4
# ============================================================================
def run_symbolic_propositions() -> Dict[str, Any]:
    a_F, p, P_F, P_F0, eta_F, A, lam = sp.symbols(
        "a_F p P_F P_F0 eta_F A lambda", positive=True
    )
    V_0, eps_0, C_const, n_exp = sp.symbols("V_0 eps_0 C n", real=True)
    H_A0, E_sym, Omega_m0, R_b0, A_eq, c_0 = sp.symbols(
        "H_A0 E Omega_m0 R_b0 A_eq c_0", positive=True
    )

    # --- Proposition 1A: Single-driver causal lock, algebraic ratio & local history gauge ---
    A_def = a_F / p
    A_rescaled = (lam * a_F) / (lam * p)
    res_gauge_A = sp.simplify(sp.diff(A_rescaled, lam))

    # Local history gauge: (a_F(t), p(t), dt) -> (lam(t) a_F(t), lam(t) p(t), lam(t)^(-1) dt) with lam(t_0) = 1
    dt_sym = sp.Symbol("dt", positive=True)
    dtau_orig = p * dt_sym
    dtau_rescaled = (lam * p) * (dt_sym / lam)
    res_gauge_dtau = sp.simplify(dtau_rescaled - dtau_orig)

    # --- Proposition 1B: Mechanical constitutive interface & n -> 3 log limit ---
    eps_power = eps_0 - (C_const / (3 - n_exp)) * (a_F ** (3 - n_exp) - 1)
    eps_log = sp.limit(eps_power, n_exp, 3)
    res_eps_log = sp.simplify(eps_log - (eps_0 - C_const * sp.log(a_F)))

    E_F_log = V_0 * (eps_0 - C_const * sp.log(a_F))
    Pi_F_log = sp.simplify(-sp.diff(E_F_log, a_F) / (3 * V_0 * a_F ** 2))
    K_Pi_log = sp.simplify(
        (a_F * sp.diff(E_F_log, a_F, 2) - 2 * sp.diff(E_F_log, a_F)) / (9 * V_0 * a_F ** 2)
    )
    res_Pi_log = sp.simplify(Pi_F_log - (C_const / 3) * a_F ** (-3))
    res_K_minus_Pi_log = sp.simplify(K_Pi_log - Pi_F_log)

    # --- Proposition 1C: Scale reconstruction from Noether conservation ---
    eta_of_a = a_F ** (-3)
    p_of_a = sp.sqrt(eta_of_a)
    A_of_a = sp.simplify(a_F / p_of_a)
    res_A_5_2 = sp.simplify(A_of_a - a_F ** sp.Rational(5, 2))

    a_of_A = A ** sp.Rational(2, 5)
    p_of_A = A ** sp.Rational(-3, 5)
    eta_of_A = A ** sp.Rational(-6, 5)
    res_inv_A = sp.simplify((a_of_A / p_of_A) - A)
    res_inv_p2 = sp.simplify(p_of_A ** 2 - eta_of_A)
    res_inv_Q = sp.simplify(eta_of_A * (a_of_A ** 3) - 1)

    # --- Proposition 2A: Disformal coframe & One-charge two-measure volume Jacobian ---
    # Foundation coframe: e^0_F = c_0 dt, e^i_F = a_F dx^i
    # Operational coframe: e^0_op = p e^0_F = c_0 dtau, e^i_op = p^(-1) e^i_F = (a_F/p) dx^i = A dx^i
    dV_F_over_dV_op = sp.simplify(((a_of_A) ** 3) / (A ** 3))
    res_coframe_vol3 = sp.simplify(dV_F_over_dV_op - p_of_A ** 3)
    det_g_op_over_g_F = sp.simplify(p_of_A * (p_of_A ** (-3)))
    res_coframe_det4 = sp.simplify(det_g_op_over_g_F - eta_of_A ** (-1))

    n_op_of_A = sp.simplify((p_of_A ** 3) * eta_of_A)
    res_jacobian = sp.simplify(n_op_of_A - A ** (-3))

    # --- Proposition 2B: Conserved-current phase action S_C[g_op, J_C^mu, theta_C] & cold branch ---
    # S_C = int d^4x [ J_C^mu d_mu theta_C - (sqrt(-g_op)/c_0) rho_C(n_C,op) ],
    # where J_C^mu is a contravariant vector density and n_C,op = sqrt(g_op_munu J_C^mu J_C^nu) / sqrt(-g_op) > 0.
    # For the general affine zero-sound-speed family rho_C(n_op) = mu_C0 * n_op + eps_vac:
    n_op, mu_C0, eps_vac = sp.symbols("n_op mu_C0 eps_vac", positive=True)
    rho_C_affine = mu_C0 * n_op + eps_vac
    p_C_affine = sp.simplify(n_op * sp.diff(rho_C_affine, n_op) - rho_C_affine)
    cs2_affine = sp.simplify(n_op * sp.diff(rho_C_affine, n_op, 2) / sp.diff(rho_C_affine, n_op))
    res_affine_p = sp.simplify(p_C_affine - (-eps_vac))

    # Once-only vacuum ledger assigns eps_vac -> 0 (into Lambda_eff), selecting rho_C = mu_C0 * n_op:
    rho_C = mu_C0 * n_op
    p_C = sp.simplify(n_op * sp.diff(rho_C, n_op) - rho_C)
    cs2_C = sp.simplify(sp.diff(p_C, n_op) / sp.diff(rho_C, n_op))

    # Vary S = integral[J^mu theta_,mu - sqrt(-g) rho(n)/c0] in
    # a local Minkowski frame. J^mu = n u^mu/c0, n=sqrt(J0^2-J1^2).
    J0, J1, mu, c_action = sp.symbols("J0 J1 mu c_action", positive=True)
    n_J = sp.sqrt(J0**2 - J1**2)
    phase_grad = [sp.diff(mu * n_J / c_action, J) for J in (J0, J1)]
    expected_grad = [mu * J0 / (c_action * n_J), -mu * J1 / (c_action * n_J)]
    action_residuals = [sp.simplify(a-b) for a, b in zip(phase_grad, expected_grad)]
    action_norm_residual = sp.simplify(phase_grad[0]**2-phase_grad[1]**2-mu**2/c_action**2)

    # --- Proposition 2C: Friedmann pullback & matter-era tau vs t ratio ---
    # dA/A = (5/2) da_F/a_F => (1/A dA/dtau)^2 = (25/4)(1/a_F da_F/dtau)^2
    # Since dtau = p dt = a_F^(-3/2) dt, da_F/dtau = a_F^(3/2) da_F/dt
    # Therefore (25/4)(1/a_F da_F/dtau)^2 = (25/4) a_F (da_F/dt)^2
    daF_dt = sp.Symbol("daF_dt", real=True)
    daF_dtau = (a_F ** sp.Rational(3, 2)) * daF_dt
    H_A_sq_from_aF = sp.simplify((sp.Rational(5, 2) * daF_dtau / a_F) ** 2)
    res_pullback = sp.simplify(H_A_sq_from_aF - sp.Rational(25, 4) * a_F * (daF_dt ** 2))

    # Matter-era operational proper age Delta_tau vs foundation coordinate age Delta_t:
    # E_mat(u) = sqrt(Omega_m0) u^(-3/2)
    # Delta_tau_mat(A) = int_0^A du / (u E_mat(u)) ~ int_0^A u^(1/2) du = (2/3) A^(3/2)
    # Delta_t_mat(A)   = int_0^A u^(-2/5) du / E_mat(u) ~ int_0^A u^(11/10) du = (10/21) A^(21/10)
    # Wait: dt = dtau / p(u) = u^(+3/5) dtau = u^(+3/5) du / (u H_A0 E(u)) = u^(-2/5) du / (H_A0 E(u))!
    # Wait: let's verify! Since dtau = p(A) dt = A^(-3/5) dt, what is dt in terms of dtau?
    # dt = dtau / p(A) = A^(+3/5) dtau = A^(+3/5) [dA / (A H_A0 E(A))] = A^(-2/5) dA / (H_A0 E(A))!
    # In matter domination E(u) = sqrt(Omega_m0) u^(-3/2), so:
    # u^(-2/5) / E(u) = u^(-2/5 + 3/2) / sqrt(Omega_m0) = u^(11/10) / sqrt(Omega_m0),
    # whose integral from 0 to A is (10/21) A^(21/10) / (H_A0 sqrt(Omega_m0)).
    # Thus Delta_tau_mat(A) / Delta_t_mat(A) = [(2/3) A^(3/2)] / [(10/21) A^(21/10)] = (7/5) A^(-3/5) = (7/5) p(A)!
    u_sym = sp.Symbol("u", positive=True)
    dtau_mat_int = sp.integrate(u_sym ** sp.Rational(1, 2), (u_sym, 0, A))
    dt_mat_int = sp.integrate(u_sym ** sp.Rational(11, 10), (u_sym, 0, A))
    ratio_tau_to_t_mat = sp.simplify((dtau_mat_int / dt_mat_int) / p_of_A)
    res_tau_to_t_mat = sp.simplify(ratio_tau_to_t_mat - sp.Rational(7, 5))

    # --- Proposition 3: BBN coframe clock cancellation (weak freeze-out + D burn) ---
    Gamma_n2p_0, Gamma_p2n_0, X_n, H_op = sp.symbols(
        "Gamma_n2p_0 Gamma_p2n_0 X_n H_op", positive=True
    )
    dXn_dA_coord = sp.simplify(
        (-p * Gamma_n2p_0 * X_n + p * Gamma_p2n_0 * (1 - X_n)) / (p * A * H_op)
    )
    dXn_dA_op = sp.simplify(
        (-Gamma_n2p_0 * X_n + Gamma_p2n_0 * (1 - X_n)) / (A * H_op)
    )
    res_bbn_cancel = sp.simplify(dXn_dA_coord - dXn_dA_op)
    res_bbn_dp = sp.simplify(sp.diff(dXn_dA_coord, p))

    # Post-bottleneck 2-body deuterium destruction ODE cancellation
    n_b_sym, sigv_D_0, Y_D_sym = sp.symbols("n_b sigv_D_0 Y_D", positive=True)
    dYD_dA_coord = sp.simplify((-p * n_b_sym * sigv_D_0 * (Y_D_sym ** 2)) / (p * A * H_op))
    res_deut_burn_dp = sp.simplify(sp.diff(dYD_dA_coord, p))
    # Same charge and dV_F=p^3 dV_op fix n_F=p^-3 n_op. A rate
    # coefficient has volume/time dimensions, hence sigv_F,t=p^4 sigv_op,tau.
    res_reaction_weight = sp.simplify((n_b_sym/p**3)*(p**4*sigv_D_0)-p*n_b_sym*sigv_D_0)

    # --- Proposition 4A: Analytical logarithmic sound horizon derivative ---
    rs_analyt = (
        (2 * c_0)
        / (H_A0 * sp.sqrt(3 * Omega_m0 * R_b0))
        * sp.log(
            (sp.sqrt(1 + R_b0 * A) + sp.sqrt(R_b0 * A + R_b0 * A_eq))
            / (1 + sp.sqrt(R_b0 * A_eq))
        )
    )
    drs_dA = sp.simplify(sp.diff(rs_analyt, A))
    rs_integrand_exact = c_0 / (
        H_A0 * sp.sqrt(3 * Omega_m0 * (1 + R_b0 * A) * (A + A_eq))
    )
    res_rs_ode = sp.simplify(sp.simplify(drs_dA / rs_integrand_exact) - 1)

    # --- Proposition 4B: Growth index gamma = 6/11 + (15/2057)(1 - Omega_m) ---
    eps_sym = sp.Symbol("eps", real=True)
    x_of_eps = -eps_sym / (1 - eps_sym)
    hyp_2nd = 1 + sp.Rational(2, 11) * x_of_eps + sp.Rational(16, 187) * (x_of_eps ** 2)
    dhyp_dx = sp.Rational(2, 11) + sp.Rational(32, 187) * x_of_eps
    f_of_eps = sp.series(1 + 3 * x_of_eps * dhyp_dx / hyp_2nd, eps_sym, 0, 3).removeO()
    gamma_of_eps = sp.series(sp.log(f_of_eps) / sp.log(1 - eps_sym), eps_sym, 0, 2).removeO()
    gamma0_sym = gamma_of_eps.subs(eps_sym, 0)
    gamma1_sym = sp.diff(gamma_of_eps, eps_sym).subs(eps_sym, 0)
    res_gamma0 = float(sp.simplify(gamma0_sym - sp.Rational(6, 11)))
    res_gamma1 = float(sp.simplify(gamma1_sym - sp.Rational(15, 2057)))

    # --- Proposition 4C: Parametrized chronometer matter-era ratio ---
    # dtau_eff = p(A)^beta dtau = A^(-3*beta/5) dtau
    # In matter era, integrand is u^(1/2 - 3*beta/5) / (H_A0 sqrt(Omega_m0))
    beta_sym = sp.Symbol("beta", negative=False)
    # Evaluate for general rational beta = 1 as exact check, plus symbolic derivative check
    tau_eff_mat_integrand = u_sym ** (sp.Rational(1, 2) - sp.Rational(3, 5) * beta_sym)
    tau_eff_mat_formula = (A ** (sp.Rational(3, 2) - sp.Rational(3, 5) * beta_sym)) / (
        sp.Rational(3, 2) - sp.Rational(3, 5) * beta_sym
    )
    res_tau_eff_deriv = sp.simplify(sp.diff(tau_eff_mat_formula, A) - tau_eff_mat_integrand.subs(u_sym, A))
    ratio_tau_eff_mat = sp.powsimp(
        (tau_eff_mat_formula / dtau_mat_int) / (p_of_A ** beta_sym), force=True
    )
    res_ratio_tau_eff_mat = sp.simplify(ratio_tau_eff_mat - 5 / (5 - 2 * beta_sym))

    return {
        "prop1_gauge_dA_dlambda": float(res_gauge_A),
        "prop1_gauge_dtau_residual": float(res_gauge_dtau),
        "prop1_log_limit_eps_residual": float(res_eps_log),
        "prop1_log_limit_Pi_residual": float(res_Pi_log),
        "prop1_log_limit_K_minus_Pi": float(res_K_minus_Pi_log),
        "prop1_A_minus_a_5_2": float(res_A_5_2),
        "prop1_inversion_residuals": [
            float(res_inv_A),
            float(res_inv_p2),
            float(res_inv_Q),
        ],
        "prop2_coframe_vol3_residual": float(res_coframe_vol3),
        "prop2_coframe_det4_residual": float(res_coframe_det4),
        "prop2_jacobian_n_op_minus_A_minus_3": float(res_jacobian),
        "prop2_affine_p_residual": float(res_affine_p),
        "prop2_affine_cs2": float(cs2_affine),
        "prop2_cold_branch_p_C": float(p_C),
        "prop2_cold_branch_cs2_C": float(cs2_C),
        "prop2_phase_action_variation_residuals": [float(x) for x in action_residuals],
        "prop2_phase_action_norm_residual": float(action_norm_residual),
        "prop2_friedmann_pullback_residual": float(res_pullback),
        "prop2_matter_era_tau_over_t_coeff": "7/5",
        "prop2_matter_era_tau_over_t_residual": float(res_tau_to_t_mat),
        "prop3_bbn_boltzmann_cancellation": float(res_bbn_cancel),
        "prop3_bbn_boltzmann_dp_derivative": float(res_bbn_dp),
        "prop3_deuterium_burn_dp_derivative": float(res_deut_burn_dp),
        "prop3_reaction_volume_time_weight_residual": float(res_reaction_weight),
        "prop4_sound_horizon_ode_residual": float(res_rs_ode),
        "prop4_growth_index_gamma0_residual": res_gamma0,
        "prop4_growth_index_gamma1_residual": res_gamma1,
        "prop4_tau_eff_deriv_residual": float(res_tau_eff_deriv),
        "prop4_tau_eff_ratio_residual": float(res_ratio_tau_eff_mat),
    }


# ============================================================================
# Section 2: Cosmological Background, Ages, and BBN Relativistic Integration
# ============================================================================
def compute_background_parameters() -> Dict[str, float]:
    a_rad = (math.pi ** 2) * (KB_J_K ** 4) / (15.0 * (HBAR_J_S ** 3) * (C0_M_S ** 3))
    rho_gamma0 = a_rad * (T_CMB0_K ** 4) / (C0_M_S ** 2)
    h100_s_inv = (100.0e3) / MPC_M
    rho_crit_100 = 3.0 * (h100_s_inv ** 2) / (8.0 * math.pi * G_SI)
    omega_gamma = rho_gamma0 / rho_crit_100
    neutrino_factor = 1.0 + (7.0 / 8.0) * ((4.0 / 11.0) ** (4.0 / 3.0)) * N_EFF_REL
    omega_r = omega_gamma * neutrino_factor

    omega_m_early = OMEGA_B_H2 + OMEGA_C_H2
    omega_m_late = OMEGA_B_H2 + OMEGA_C_H2 + OMEGA_NU_H2

    Omega_gamma0 = omega_gamma / (H_LITTLE ** 2)
    Omega_r0 = omega_r / (H_LITTLE ** 2)
    Omega_b0 = OMEGA_B_H2 / (H_LITTLE ** 2)
    Omega_C0 = OMEGA_C_H2 / (H_LITTLE ** 2)
    Omega_m0_early = omega_m_early / (H_LITTLE ** 2)
    Omega_m0_late = omega_m_late / (H_LITTLE ** 2)
    Omega_Lambda0 = 1.0 - Omega_m0_late - Omega_r0

    A_eq = omega_r / omega_m_early
    z_eq = (1.0 / A_eq) - 1.0

    a0_refg = (3.0 / (5.0 * math.pi)) * C0_M_S * H0_S_INV
    a0_sparc = 1.20e-10

    # Unclustered homogeneous cosmological phase density inside r_gal = 10 kpc:
    rho_crit_0 = 3.0 * (H0_S_INV ** 2) / (8.0 * math.pi * G_SI)
    rho_C0_si = Omega_C0 * rho_crit_0
    r_gal_10kpc_m = 10.0e3 * (MPC_M / 1.0e6)
    g_bg_dust_10kpc = (4.0 * math.pi / 3.0) * G_SI * rho_C0_si * r_gal_10kpc_m
    g_bg_over_a0_refg = g_bg_dust_10kpc / a0_refg

    return {
        "T_CMB0_K": T_CMB0_K,
        "N_eff": N_EFF_REL,
        "h": H_LITTLE,
        "H0_km_s_Mpc": H0_KM_S_MPC,
        "H0_inv_Gyr": H0_INV_GYR,
        "omega_gamma": omega_gamma,
        "omega_r": omega_r,
        "omega_b": OMEGA_B_H2,
        "omega_C": OMEGA_C_H2,
        "omega_m_early": omega_m_early,
        "omega_m_late": omega_m_late,
        "Omega_gamma0": Omega_gamma0,
        "Omega_r0": Omega_r0,
        "Omega_b0": Omega_b0,
        "Omega_C0": Omega_C0,
        "Omega_m0_early": Omega_m0_early,
        "Omega_m0_late": Omega_m0_late,
        "Omega_Lambda0": Omega_Lambda0,
        "A_eq": A_eq,
        "a_F_eq": A_eq ** (2.0 / 5.0),
        "p_eq": A_eq ** (-3.0 / 5.0),
        "eta_F_eq": A_eq ** (-6.0 / 5.0),
        "z_eq": z_eq,
        "z_eq_planck2018": 3402.0,
        "z_eq_planck2018_err": 26.0,
        "z_eq_sigma_tension": abs(z_eq - 3402.0) / 26.0,
        "a0_refg_m_s2": a0_refg,
        "a0_sparc_m_s2": a0_sparc,
        "a0_rel_diff_vs_sparc": (a0_refg - a0_sparc) / a0_sparc,
        "g_bg_dust_10kpc_m_s2": g_bg_dust_10kpc,
        "g_bg_dust_10kpc_over_a0_refg": g_bg_over_a0_refg,
    }


def ee_energy_and_entropy_factors(T_mev: float) -> Tuple[float, float, float]:
    """
    Distinct relativistic Fermi-Dirac energy density factor f_rho(z_e),
    pressure factor f_P(z_e), and entropy factor f_s(z_e) = (3/4) f_rho + (1/4) f_P
    for e+e- pairs (Pitrou et al. 2018, Phys. Rep. 754, 1).
    """
    x = M_E_MEV / max(T_mev, 1.0e-4)
    if x > 65.0:
        return 0.0, 0.0, 0.0
    norm_0 = (7.0 / 8.0) * (math.pi ** 4) / 15.0
    u_max = max(35.0, x + 30.0)
    f_rho_int, _ = quad(
        lambda u: (u ** 2) * math.sqrt(u * u + x * x) / (math.exp(math.sqrt(u * u + x * x)) + 1.0),
        0.0,
        u_max,
        epsabs=1.0e-12,
        epsrel=1.0e-12,
    )
    f_p_int, _ = quad(
        lambda u: (u ** 4) / (math.sqrt(u * u + x * x) * (math.exp(math.sqrt(u * u + x * x)) + 1.0)),
        0.0,
        u_max,
        epsabs=1.0e-12,
        epsrel=1.0e-12,
    )
    f_rho = float(f_rho_int / norm_0)
    f_p = float(f_p_int / norm_0)
    f_s = 0.75 * f_rho + 0.25 * f_p
    return f_rho, f_p, f_s


def g_star_eff(T_mev: float) -> Tuple[float, float, float, float]:
    """
    Returns (g_star_rho, t_nu_over_t_gamma, f_rho, f_s) using the entropy factor f_s
    for T_nu / T_gamma = [(4/11)(1 + (7/4) f_s)]^(1/3) and the energy factor f_rho
    for the energy density g_star_rho = 2 + (7/2) f_rho + (7/4) N_eff (T_nu / T_gamma)^4.
    """
    f_rho, _, f_s = ee_energy_and_entropy_factors(T_mev)
    t_nu_over_t_gamma = ((4.0 + 7.0 * f_s) / 11.0) ** (1.0 / 3.0)
    g_photons = 2.0
    g_ee_rho = 2.0 * (7.0 / 8.0) * 2.0 * f_rho
    g_nu_rho = 2.0 * (7.0 / 8.0) * N_EFF_REL * (t_nu_over_t_gamma ** 4)
    return g_photons + g_ee_rho + g_nu_rho, t_nu_over_t_gamma, f_rho, f_s


def A_of_T_bbn(T_mev: float) -> float:
    """
    Entropy-conserving operational scale factor A(T_gamma) during e+e- annihilation:
    s_{gamma+ee}(T) A^3 = const => A(T) = T_{gamma,0} / [T * (1 + (7/4) f_s(T))^(1/3)].
    """
    _, _, _, f_s = g_star_eff(T_mev)
    return float(T_CMB0_MEV / (T_mev * ((1.0 + 1.75 * f_s) ** (1.0 / 3.0))))


def hubble_bbn_s_inv(T_mev: float) -> float:
    g_rho, _, _, _ = g_star_eff(T_mev)
    return float(
        np.sqrt((8.0 * (np.pi ** 3) / 90.0) * g_rho) * (T_mev ** 2) / (M_PL_MEV * HBAR_MEV_S)
    )


def weak_rates_n_p(
    T_mev: float, tau_n_s: float = TAU_N_PDG_S, c_rc: float = RC_SCAT_CORR
) -> Tuple[float, float]:
    _, t_nu_ratio, _, _ = g_star_eff(T_mev)
    T_nu = T_mev * t_nu_ratio
    z_e = M_E_MEV / T_mev
    z_nu = M_E_MEV / T_nu
    q = Q0_RATIO

    I_0 = (
        ((2.0 * q ** 4 - 9.0 * q ** 2 - 8.0) / 60.0) * np.sqrt(q ** 2 - 1.0)
        + 0.25 * q * np.log(q + np.sqrt(q ** 2 - 1.0))
    )
    prefactor = 1.0 / (tau_n_s * I_0)

    eps_max = max(q + 25.0 / max(z_e, 0.05), 15.0)
    eps = np.linspace(1.0, eps_max, 800)
    p_e = np.sqrt(np.maximum(eps ** 2 - 1.0, 0.0))

    def fd(x_arr: np.ndarray) -> np.ndarray:
        x_clip = np.clip(x_arr, -100.0, 100.0)
        return np.where(
            x_clip > 0,
            np.exp(-x_clip) / (1.0 + np.exp(-x_clip)),
            1.0 / (1.0 + np.exp(x_clip)),
        )

    eps_nu_pos = eps + q
    rate_n2p_pos = c_rc * eps * p_e * (eps_nu_pos ** 2) * fd(z_e * eps) * (1.0 - fd(z_nu * eps_nu_pos))
    rate_p2n_pos = c_rc * eps * p_e * (eps_nu_pos ** 2) * (1.0 - fd(z_e * eps)) * fd(z_nu * eps_nu_pos)

    eps_nu_cap = np.linspace(0.0, eps_max, 800)
    eps_e_cap = eps_nu_cap + q
    p_e_cap = np.sqrt(eps_e_cap ** 2 - 1.0)
    rate_n2p_cap = c_rc * eps_e_cap * p_e_cap * (eps_nu_cap ** 2) * fd(z_nu * eps_nu_cap) * (1.0 - fd(z_e * eps_e_cap))
    rate_p2n_cap = c_rc * eps_e_cap * p_e_cap * (eps_nu_cap ** 2) * (1.0 - fd(z_nu * eps_nu_cap)) * fd(z_e * eps_e_cap)

    eps_dec = np.linspace(1.0, q, 2500)
    p_e_dec = np.sqrt(np.maximum(eps_dec ** 2 - 1.0, 0.0))
    eps_nu_dec = q - eps_dec
    rate_n2p_dec = eps_dec * p_e_dec * (eps_nu_dec ** 2) * (1.0 - fd(z_e * eps_dec)) * (1.0 - fd(z_nu * eps_nu_dec))
    rate_p2n_dec = eps_dec * p_e_dec * (eps_nu_dec ** 2) * fd(z_e * eps_dec) * fd(z_nu * eps_nu_dec)

    lam_n2p = prefactor * (
        trapezoid(rate_n2p_pos, eps)
        + trapezoid(rate_n2p_cap, eps_nu_cap)
        + trapezoid(rate_n2p_dec, eps_dec)
    )
    lam_p2n = prefactor * (
        trapezoid(rate_p2n_pos, eps)
        + trapezoid(rate_p2n_cap, eps_nu_cap)
        + trapezoid(rate_p2n_dec, eps_dec)
    )
    return float(lam_n2p), float(lam_p2n)


def d_ln_A_d_ln_T_bbn(T_mev: float) -> float:
    """Entropy-conserving cooling derivative; used in BOTH reference and mutation."""
    eps = 1.0e-3
    r_plus = g_star_eff(T_mev * (1.0 + eps))[1]
    r_minus = g_star_eff(T_mev * (1.0 - eps))[1]
    return -(1.0 + (math.log(r_plus)-math.log(r_minus))/(2.0*eps))


def deuterium_destruction_rhs(yd: float, nb: float, xp: float,
                              rates: Tuple[float, float, float]) -> float:
    """For yd=n_D/n_p with fixed proton reservoir; identical-d factor 1/2*2=1."""
    r_dp, r_ddn, r_ddp = rates
    return -nb*xp*(r_dp*yd + (r_ddn+r_ddp)*yd**2)


def run_bbn_verification(bg: Dict[str, float]) -> Tuple[Dict[str, Any], Dict[str, np.ndarray]]:
    Omega_C0 = bg["Omega_C0"]
    Omega_gamma0 = bg["Omega_gamma0"]

    # Check entropy vs energy factors at T = 0.20 MeV
    g_rho_02, tnu_tg_02, f_rho_02, f_s_02 = g_star_eff(0.20)

    # Consistent entropy-mapped scale A(T), redshift z(T), cadence p(A(T)), and rho_C / rho_rad(T)
    def rho_C_over_rho_rad(T_mev: float) -> Tuple[float, float, float, float]:
        g_rho, _, _, f_s = g_star_eff(T_mev)
        A_val = A_of_T_bbn(T_mev)
        z_val = (1.0 / A_val) - 1.0
        p_val = A_val ** (-0.6)
        # rho_C(A) = Omega_C0 * rho_crit0 * A^(-3)
        # rho_rad(T) = (g_rho / 2) * rho_gamma(T) = (g_rho / 2) * Omega_gamma0 * rho_crit0 * (T / T_CMB0)^4
        # Since T / T_CMB0 = A^(-1) * (1 + 1.75*f_s)^(-1/3), we have:
        ratio = (Omega_C0 * (A_val ** -3)) / (
            0.5 * g_rho * Omega_gamma0 * ((T_mev / T_CMB0_MEV) ** 4)
        )
        return A_val, z_val, p_val, float(ratio)

    A_freeze, z_freeze, p_freeze, rho_C_over_rho_r_freeze = rho_C_over_rho_rad(0.80)
    eta_F_freeze = A_freeze ** (-1.2)

    def solve_weak_freezeout(tau_n_s: float, c_rc: float = RC_SCAT_CORR) -> solve_ivp:
        def boltzmann_rhs(ln_T: float, y: np.ndarray) -> np.ndarray:
            T_mev = float(np.exp(ln_T))
            X_n = float(y[0])
            lam_n2p, lam_p2n = weak_rates_n_p(T_mev, tau_n_s, c_rc)
            H_s = hubble_bbn_s_inv(T_mev)
            dtau_dlnT = d_ln_A_d_ln_T_bbn(T_mev) / H_s
            dXn_dlnT = dtau_dlnT * (-lam_n2p * X_n + lam_p2n * (1.0 - X_n))
            return np.array([dXn_dlnT, dtau_dlnT])

        T_init = 10.0
        Xn_init = 1.0 / (1.0 + np.exp(Q_NP_MEV / T_init))
        lnT_eval = np.linspace(np.log(T_init), np.log(0.04), 650)
        return solve_ivp(
            boltzmann_rhs,
            (np.log(T_init), np.log(0.04)),
            np.array([Xn_init, 0.0]),
            t_eval=lnT_eval,
            method="DOP853",
            rtol=1.0e-10,
            atol=1.0e-12,
        )

    sol_bbn_pdg = solve_weak_freezeout(TAU_N_PDG_S, RC_SCAT_CORR)
    sol_bbn_bottle = solve_weak_freezeout(TAU_N_BOTTLE_S, RC_SCAT_CORR)
    if not (sol_bbn_pdg.success and sol_bbn_bottle.success):
        raise RuntimeError("Born weak-rate integration failed")

    T_grid = np.exp(sol_bbn_pdg.t)
    Xn_grid = sol_bbn_pdg.y[0]
    t_sec_grid = sol_bbn_pdg.y[1]
    Xn_eq_grid = 1.0 / (1.0 + np.exp(Q_NP_MEV / T_grid))

    eta_10 = 273.715 * OMEGA_B_H2
    # Declared analytic bottleneck prescription, not a reaction-network solution.
    T_nuc_mev = B_DEUT_MEV / (28.55 - np.log(eta_10 / 6.123))

    Xn_nuc_pdg = float(np.interp(np.log(T_nuc_mev), sol_bbn_pdg.t[::-1], sol_bbn_pdg.y[0][::-1]))
    t_nuc_sec_pdg = float(np.interp(np.log(T_nuc_mev), sol_bbn_pdg.t[::-1], sol_bbn_pdg.y[1][::-1]))
    Xn_freeze_pdg = float(Xn_nuc_pdg * np.exp(t_nuc_sec_pdg / TAU_N_PDG_S))

    Xn_nuc_bottle = float(np.interp(np.log(T_nuc_mev), sol_bbn_bottle.t[::-1], sol_bbn_bottle.y[0][::-1]))
    t_nuc_sec_bottle = float(np.interp(np.log(T_nuc_mev), sol_bbn_bottle.t[::-1], sol_bbn_bottle.y[1][::-1]))
    Xn_freeze_bottle = float(Xn_nuc_bottle * np.exp(t_nuc_sec_bottle / TAU_N_BOTTLE_S))

    A_nuc, z_nuc, p_nuc, rho_C_over_rho_r_nuc = rho_C_over_rho_rad(T_nuc_mev)

    Y_p_pdg_tau = 2.0 * Xn_nuc_pdg
    Y_p_bottle = 2.0 * Xn_nuc_bottle

    # Reduced destruction-only clock diagnostic, NOT a full abundance network.
    # The explicit analytic rate prescription below is retained as a reproducible
    # test input. Its coefficients are NOT asserted to reproduce a published
    # NACRE/Coc/Adelberger evaluation or its uncertainties. No observed D/H enters.
    N_AVOGADRO = 6.02214076e23
    HBAR_C_MEV_CM = 1.973269804e-11
    ZETA_3 = 1.2020569031595942
    eta_b = eta_10 * 1.0e-10
    Xp_post = 1.0 - Y_p_pdg_tau
    YD_init_burn = Xn_nuc_pdg / Xp_post
    T_burn_start = 0.0725  # Declared diagnostic initial condition, not a fitted abundance
    T_burn_end = 0.0100

    def analytic_deut_rates_cm3_s(T_mev: float) -> Tuple[float, float, float]:
        T9 = T_mev * (MEV_IN_KELVIN / 1.0e9)
        t13 = T9 ** (1.0 / 3.0)
        t23 = T9 ** (2.0 / 3.0)
        # Illustrative d+p coefficient, in cm^3/s after division by N_A
        r_dp = (
            2.24e3
            * (T9 ** (-2.0 / 3.0))
            * math.exp(-3.720 / t13)
            * (1.0 + 0.112 * t13 + 3.38 * t23 + 2.65 * T9)
            / N_AVOGADRO
        )
        # Illustrative two d+d channel coefficients in the same units
        r_ddn = (
            3.90e8
            * (T9 ** (-2.0 / 3.0))
            * math.exp(-4.258 / t13)
            * (1.0 + 0.098 * t13 + 0.765 * t23 + 0.50 * T9)
            / N_AVOGADRO
        )
        r_ddp = (
            4.17e8
            * (T9 ** (-2.0 / 3.0))
            * math.exp(-4.258 / t13)
            * (1.0 + 0.098 * t13 + 0.518 * t23 + 0.355 * T9)
            / N_AVOGADRO
        )
        return r_dp, r_ddn, r_ddp

    def deut_rhs_operational(ln_T: float, y: np.ndarray) -> np.ndarray:
        T_mev = float(np.exp(ln_T))
        yd = float(y[0])
        _, _, _, f_s = g_star_eff(T_mev)
        n_gamma_cm3 = (2.0 * ZETA_3 / (math.pi ** 2)) * ((T_mev / HBAR_C_MEV_CM) ** 3)
        n_b_op_cm3 = eta_b * n_gamma_cm3 * (1.0 + 1.75 * f_s)
        rates = analytic_deut_rates_cm3_s(T_mev)
        H_op = hubble_bbn_s_inv(T_mev)
        dtau_dlnT = d_ln_A_d_ln_T_bbn(T_mev) / H_op
        dyd_dtau = deuterium_destruction_rhs(yd, n_b_op_cm3, Xp_post, rates)
        return np.array([dtau_dlnT * dyd_dtau])

    def deut_rhs_foundation(ln_T: float, y: np.ndarray) -> np.ndarray:
        T_mev = float(np.exp(ln_T))
        yd = float(y[0])
        A_val = A_of_T_bbn(T_mev)
        p_val = A_val ** (-0.6)
        _, _, _, f_s = g_star_eff(T_mev)
        n_gamma_cm3 = (2.0 * ZETA_3 / (math.pi ** 2)) * ((T_mev / HBAR_C_MEV_CM) ** 3)
        n_b_op_cm3 = eta_b * n_gamma_cm3 * (1.0 + 1.75 * f_s)
        # dV_F=p^3 dV_op, n_F=p^-3 n_op; volume/time units give sigv_F,t=p^4 sigv_op,tau.
        # Apply these separately, rather than inserting the desired cancellation.
        rates_F = tuple(p_val**4 * r for r in analytic_deut_rates_cm3_s(T_mev))
        n_b_F = n_b_op_cm3 / p_val**3
        H_t = p_val * hubble_bbn_s_inv(T_mev)
        dt_dlnT = d_ln_A_d_ln_T_bbn(T_mev) / H_t
        dyd_dt = deuterium_destruction_rhs(yd, n_b_F, Xp_post, rates_F)
        return np.array([dt_dlnT * dyd_dt])

    sol_deut_op = solve_ivp(
        deut_rhs_operational,
        (np.log(T_burn_start), np.log(T_burn_end)),
        np.array([YD_init_burn]),
        method="DOP853",
        rtol=1.0e-11,
        atol=1.0e-14,
    )
    sol_deut_found = solve_ivp(
        deut_rhs_foundation,
        (np.log(T_burn_start), np.log(T_burn_end)),
        np.array([YD_init_burn]),
        method="DOP853",
        rtol=1.0e-11,
        atol=1.0e-14,
    )
    D_over_H_ode_op = float(sol_deut_op.y[0, -1])
    D_over_H_ode_found = float(sol_deut_found.y[0, -1])
    D_over_H_ode_coframe_diff = abs(D_over_H_ode_op - D_over_H_ode_found) / D_over_H_ode_op
    if not (sol_deut_op.success and sol_deut_found.success):
        raise RuntimeError("Reduced deuterium clock integration failed")

    # Independent analytic reference: y'=-a*y-b*y^2 with constant inputs.
    # Its closed solution detects the extra-Xp regression without nuclear data.
    a_test, b_test, y0_test, t_test = 7*.75*2, 7*.75*8, .2, .3
    exact_test = a_test*y0_test*math.exp(-a_test*t_test)/(a_test+b_test*y0_test*(1-math.exp(-a_test*t_test)))
    numeric_test = solve_ivp(lambda t, y: [deuterium_destruction_rhs(y[0], 7, .75, (2, 3, 5))],
                             (0, t_test), [y0_test], method="DOP853", rtol=1e-12, atol=1e-14)

    summary = {
        "eta_10": float(eta_10),
        "tau_n_PDG2024_s": TAU_N_PDG_S,
        "tau_n_bottle_input_s": TAU_N_BOTTLE_S,
        "weak_rate_prescription": "Born infinite-nucleon-mass three-channel rates, normalized to input neutron lifetime",
        "capture_multiplier": RC_SCAT_CORR,
        "scientific_scope": "Kinetic and coframe diagnostics only; no precision primordial-abundance prediction or observational likelihood",
        "reduced_D_rate_provenance": "Explicit analytic test prescription in code, not a validated published nuclear-rate compilation",
        "reduced_D_T_start_MeV": T_burn_start,
        "reduced_D_T_end_MeV": T_burn_end,
        "reduced_D_YD_initial": YD_init_burn,
        "reduced_D_Xp_fixed": Xp_post,
        "reduced_D_constant_rate_regression_relerr": abs(float(numeric_test.y[0,-1])-exact_test)/exact_test,
        "reduced_D_rhs_regression_residual": deuterium_destruction_rhs(.2,7,.75,(2,3,5))+3.78,
        "H_A_at_1MeV_s_inv": hubble_bbn_s_inv(1.0),
        "f_rho_at_0p2MeV": f_rho_02,
        "f_s_at_0p2MeV": f_s_02,
        "Tnu_over_Tgamma_at_0p2MeV": tnu_tg_02,
        "A_freeze_0p8MeV": A_freeze,
        "z_freeze": float(z_freeze),
        "p_freeze": float(p_freeze),
        "eta_F_freeze": float(eta_F_freeze),
        "rho_C_over_rho_r_freeze": float(rho_C_over_rho_r_freeze),
        "A_nuc": A_nuc,
        "z_nuc": float(z_nuc),
        "p_nuc": float(p_nuc),
        "rho_C_over_rho_r_nuc": float(rho_C_over_rho_r_nuc),
        "Xn_freeze_asymptotic": Xn_freeze_bottle,
        "Xn_freeze_asymptotic_PDG_tau": Xn_freeze_pdg,
        "Xn_freeze_asymptotic_bottle_tau": Xn_freeze_bottle,
        "T_nuc_MeV": float(T_nuc_mev),
        "t_nuc_sec": t_nuc_sec_bottle,
        "t_nuc_sec_PDG_tau": t_nuc_sec_pdg,
        "t_nuc_sec_bottle_tau": t_nuc_sec_bottle,
        "Xn_at_Tnuc": Xn_nuc_bottle,
        "Xn_at_Tnuc_PDG_tau": Xn_nuc_pdg,
        "Xn_at_Tnuc_bottle_tau": Xn_nuc_bottle,
        "Y_p_at_PDG_tau_n": float(Y_p_pdg_tau),
        "Y_p_Born_bottle_tau": float(Y_p_bottle),
        "D_over_H_reduced_ODE_op": D_over_H_ode_op,
        "D_over_H_reduced_ODE_found": D_over_H_ode_found,
        "D_over_H_ODE_coframe_rel_diff": D_over_H_ode_coframe_diff,
        "D_over_H_ODE_frame_invariance_rel_diff": D_over_H_ode_coframe_diff,
    }
    curves = {
        "T_MeV": T_grid,
        "Xn_boltzmann": Xn_grid,
        "Xn_equilibrium": Xn_eq_grid,
        "t_sec": t_sec_grid,
    }
    return summary, curves


# ============================================================================
# Section 3: Sound Horizon, BAO Standard Ruler, CMB Peaks, and LSS Growth
# ============================================================================
def doran_lilley_phase_shifts(omega_b: float, r_star: float, ns: float,
                             omega_phi_ls: float = 0.0) -> Tuple[float, float, float]:
    """Approximate fits: Doran & Lilley, arXiv:astro-ph/0104486v3,
    Appendix A, Eqs.16-19,27-36. Return TOTAL phases phi_1,phi_2,phi_3.
    This implements the relative-third-phase fit, not the alternative Eq.38 fit.
    """
    b, r, q = omega_b, r_star, omega_phi_ls
    a1 = .286 + .626*b
    a2 = .1786 - 6.308*b + 174.9*b*b - 1168*b**3
    phi1 = (1.466-.466*ns)*(a1*r**a2+.291*q)
    c0 = -.1+(.213-.123*q)*math.exp(-(52-63.6*q)*b)
    c1 = .015+.063*math.exp(-3500*b*b)
    c2 = 6e-6+.137*(b-.07)**2
    c3 = .8+2.3*q+(70-126*q)*b
    delta2 = c0-c1*r-c2*r**(-c3)+.05*(ns-1)
    d1 = 9.97+(3.3-3*q)*b
    d2 = .0016-.0067*q+(.196-.22*q)*b+(2.25+2.77*q)*1e-5/b
    delta3 = 10-d1*r**d2+.08*(ns-1)
    return phi1, phi1+delta2, phi1+delta3


def run_bao_cmb_and_lss(bg: Dict[str, float]) -> Tuple[Dict[str, Any], Dict[str, np.ndarray]]:
    omega_b = bg["omega_b"]
    omega_gamma = bg["omega_gamma"]
    Omega_b0 = bg["Omega_b0"]
    Omega_C0 = bg["Omega_C0"]
    Omega_r0 = bg["Omega_r0"]
    Omega_m0_early = bg["Omega_m0_early"]
    Omega_m0_late = bg["Omega_m0_late"]
    Omega_Lambda0 = bg["Omega_Lambda0"]

    g1 = (0.0783 * (omega_b ** -0.238)) / (1.0 + 39.5 * (omega_b ** 0.763))
    g2 = 0.560 / (1.0 + 21.1 * (omega_b ** 1.81))
    z_star_hs96 = 1048.0 * (1.0 + 0.00124 * (omega_b ** -0.738)) * (1.0 + g1 * (bg["omega_m_late"] ** g2))
    z_star = 1089.92
    A_star = 1.0 / (1.0 + z_star)

    b1 = 0.313 * (bg["omega_m_late"] ** -0.419) * (1.0 + 0.607 * (bg["omega_m_late"] ** 0.674))
    b2 = 0.238 * (bg["omega_m_late"] ** 0.223)
    # Eisenstein-Hu astro-ph/9709112 Eq.4; diagnostic only. The sound-horizon
    # integration below uses the explicitly supplied Planck drag redshift.
    z_d_eh98 = (1291.0 * (bg["omega_m_late"] ** 0.251) / (1.0 + 0.659 * (bg["omega_m_late"] ** 0.828))) * (
        1.0 + b1 * (omega_b ** b2)
    )
    z_d = 1059.94
    A_d = 1.0 / (1.0 + z_d)

    R_b0 = (3.0 * omega_b) / (4.0 * omega_gamma)
    R_star = R_b0 * A_star
    R_d = R_b0 * A_d
    cs_over_c0_star = 1.0 / math.sqrt(3.0 * (1.0 + R_star))
    cs_over_c0_d = 1.0 / math.sqrt(3.0 * (1.0 + R_d))

    c_over_H0_Mpc = C0_KM_S / H0_KM_S_MPC

    # At z >= z_d > 1000 (T_nu ~ 0.19 eV > 3 m_nu), neutrinos are relativistic and already counted
    # in Omega_r0 = Omega_gamma0 * [1 + (7/8)(4/11)^(4/3) N_eff]; hence the non-relativistic matter
    # density in the pre-recombination sound-horizon integral is Omega_m,early = (omega_b + omega_C)/h^2,
    # matching A_eq = Omega_r0 / Omega_m,early in this massless-early approximation.
    # E_z/DM below use effective late matter plus radiation: an interpolation-level
    # approximation, NOT a full massive-neutrino phase-space transition calculation.
    def rs_numerical(z_val: float, omega_m_val: float = Omega_m0_early) -> float:
        A_max = 1.0 / (1.0 + z_val)
        integrand = lambda A_val: 1.0 / math.sqrt(
            3.0 * (1.0 + R_b0 * A_val) * (Omega_r0 + omega_m_val * A_val + Omega_Lambda0 * (A_val ** 4))
        )
        val, _ = quad(integrand, 0.0, A_max, epsabs=1e-13, epsrel=1e-13)
        return c_over_H0_Mpc * val

    def rs_analytical(z_val: float, omega_m_val: float = Omega_m0_early) -> float:
        A_max = 1.0 / (1.0 + z_val)
        R_max = R_b0 * A_max
        R_eq_val = R_b0 * (Omega_r0 / omega_m_val)
        prefactor = (2.0 * c_over_H0_Mpc) / math.sqrt(3.0 * omega_m_val * R_b0)
        arg = (math.sqrt(1.0 + R_max) + math.sqrt(R_max + R_eq_val)) / (1.0 + math.sqrt(R_eq_val))
        return prefactor * math.log(arg)

    rs_star_num = rs_numerical(z_star, Omega_m0_early)
    rs_star_ana = rs_analytical(z_star, Omega_m0_early)
    rs_star_rel_diff = abs(rs_star_num - rs_star_ana) / rs_star_num
    rs_star_late_approx = rs_numerical(z_star, Omega_m0_late)

    rd_num = rs_numerical(z_d, Omega_m0_early)
    rd_ana = rs_analytical(z_d, Omega_m0_early)
    rd_rel_diff = abs(rd_num - rd_ana) / rd_num
    rd_h_inv = rd_num * H_LITTLE
    rd_late_approx = rs_numerical(z_d, Omega_m0_late)

    def E_z(z_val: float) -> float:
        opz = 1.0 + z_val
        return math.sqrt(Omega_r0 * (opz ** 4) + Omega_m0_late * (opz ** 3) + Omega_Lambda0)

    def D_M_Mpc(z_val: float) -> float:
        A_min = 1.0 / (1.0 + z_val)
        integrand_A = lambda A_val: 1.0 / (
            (A_val ** 2) * math.sqrt(Omega_r0 * (A_val ** -4) + Omega_m0_late * (A_val ** -3) + Omega_Lambda0)
        )
        val, _ = quad(integrand_A, A_min, 1.0, epsabs=1e-12, epsrel=1e-12)
        return c_over_H0_Mpc * val

    DM_star = D_M_Mpc(z_star)
    theta_star_rad = rs_star_num / DM_star
    hundred_theta_star = 100.0 * theta_star_rad
    l_A = math.pi / theta_star_rad

    # Published parameter-dependent approximate peak fits; no full C_l likelihood.
    r_star_rad_mat = (Omega_r0 / Omega_m0_early) * (1.0 + z_star)
    phi_1, phi_2, phi_3 = doran_lilley_phase_shifts(omega_b, r_star_rad_mat, N_S)

    l1_pred = l_A * (1.0 - phi_1)
    l2_pred = l_A * (2.0 - phi_2)
    l3_pred = l_A * (3.0 - phi_3)

    # Planck 2018 I (2020) Table 5 observed TT spectrum peak positions and 1-sigma uncertainties
    l1_obs, l1_err = 220.6, 0.6
    l2_obs, l2_err = 538.1, 1.3
    l3_obs, l3_err = 809.8, 1.0

    # BAO distance ratios across BOSS/eBOSS/DESI redshifts
    bao_redshifts = [0.38, 0.51, 0.61, 0.85, 1.48, 2.33]
    bao_table: List[Dict[str, float]] = []
    for z_b in bao_redshifts:
        A_b = 1.0 / (1.0 + z_b)
        dm = D_M_Mpc(z_b)
        dh = c_over_H0_Mpc / E_z(z_b)
        dv = (z_b * (dm ** 2) * dh) ** (1.0 / 3.0)
        bao_table.append(
            {
                "z": z_b,
                "A": A_b,
                "a_F": A_b ** (2.0 / 5.0),
                "p": A_b ** (-3.0 / 5.0),
                "D_M_over_rd": dm / rd_num,
                "D_H_over_rd": dh / rd_num,
                "D_V_over_rd": dv / rd_num,
            }
        )

    # Sub-horizon linear growth D_+(A) and f*sigma_8(z)
    Omega_Lambda0_flat = 1.0 - Omega_m0_late

    def D_plus_hypergeom(A_val: float) -> float:
        arg = -(Omega_Lambda0_flat / Omega_m0_late) * (A_val ** 3)
        return float(A_val * hyp2f1(1.0 / 3.0, 1.0, 11.0 / 6.0, arg))

    def f_growth_hypergeom(A_val: float) -> float:
        arg = -(Omega_Lambda0_flat / Omega_m0_late) * (A_val ** 3)
        F0 = float(hyp2f1(1.0 / 3.0, 1.0, 11.0 / 6.0, arg))
        dF = (2.0 / 11.0) * float(hyp2f1(4.0 / 3.0, 2.0, 17.0 / 6.0, arg))
        return 1.0 + 3.0 * arg * (dF / F0)

    def D_plus_heath(A_val: float) -> float:
        E_m = lambda u: math.sqrt(Omega_m0_late * (u ** -3) + Omega_Lambda0_flat)
        integrand = lambda u: 1.0 / ((u * E_m(u)) ** 3)
        val, _ = quad(integrand, 0.0, A_val, epsabs=1e-13, epsrel=1e-13)
        return 2.5 * Omega_m0_late * E_m(A_val) * val

    A_ini = 1.0e-4
    D_ini = D_plus_hypergeom(A_ini)
    dD_dA_ini = D_ini * f_growth_hypergeom(A_ini) / A_ini

    def growth_ode_rhs(A_val: float, y: List[float]) -> List[float]:
        D_val, dD_val = y
        E2 = Omega_m0_late * (A_val ** -3) + Omega_Lambda0_flat
        dlnE_dA = -1.5 * Omega_m0_late * (A_val ** -4) / E2
        ddD_val = -(3.0 / A_val + dlnE_dA) * dD_val + (1.5 * Omega_m0_late / ((A_val ** 5) * E2)) * D_val
        return [dD_val, ddD_val]

    A_eval = np.linspace(1.0e-3, 1.0, 300)
    sol_growth = solve_ivp(
        growth_ode_rhs,
        (A_ini, 1.0),
        [D_ini, dD_dA_ini],
        t_eval=A_eval,
        method="DOP853",
        rtol=1e-12,
        atol=1e-14,
    )
    D1_ode = float(sol_growth.y[0, -1])
    D1_hyp = D_plus_hypergeom(1.0)
    D1_heath = D_plus_heath(1.0)
    f0_exact = f_growth_hypergeom(1.0)
    gamma_2nd_z0 = (6.0 / 11.0) + (15.0 / 2057.0) * (1.0 - Omega_m0_late)
    f0_approx_2nd = Omega_m0_late ** gamma_2nd_z0

    rsd_benchmarks = [
        {"survey": "SDSS MGS", "z": 0.15, "obs": 0.530, "err": 0.160},
        {"survey": "BOSS DR12 (z=0.38)", "z": 0.38, "obs": 0.497, "err": 0.045},
        {"survey": "BOSS DR12 (z=0.51)", "z": 0.51, "obs": 0.458, "err": 0.038},
        {"survey": "BOSS DR12 (z=0.61)", "z": 0.61, "obs": 0.436, "err": 0.034},
        {"survey": "eBOSS ELG", "z": 0.85, "obs": 0.315, "err": 0.095},
        {"survey": "eBOSS QSO", "z": 1.48, "obs": 0.462, "err": 0.045},
    ]
    rsd_table: List[Dict[str, Any]] = []
    chi2_rsd_diag = 0.0
    residuals_vec = []
    for item in rsd_benchmarks:
        z_val = item["z"]
        A_val = 1.0 / (1.0 + z_val)
        D_norm = D_plus_hypergeom(A_val) / D1_hyp
        f_val = f_growth_hypergeom(A_val)
        fs8_pred = f_val * SIGMA8_0 * D_norm
        res = fs8_pred - item["obs"]
        residuals_vec.append(res)
        sigma_diff = abs(res) / item["err"]
        chi2_rsd_diag += sigma_diff ** 2
        rsd_table.append(
            {
                "survey": item["survey"],
                "z": z_val,
                "A": A_val,
                "D_plus_norm": D_norm,
                "f_z": f_val,
                "fsigma8_refg": fs8_pred,
                "fsigma8_obs": item["obs"],
                "fsigma8_err": item["err"],
                "tension_sigma": sigma_diff,
            }
        )

    # Correlated chi^2 including Alam et al. (2017, Table 8) BOSS DR12 3x3 consensus
    # f*sigma_8 correlation matrix between overlapping z = 0.38, 0.51, 0.61 bins:
    # r_12 = 0.4773, r_23 = 0.5103, r_13 = 0.1704
    errs_vec = np.array([item["err"] for item in rsd_benchmarks], dtype=float)
    corr_mat = np.eye(len(rsd_benchmarks), dtype=float)
    corr_mat[1, 2] = corr_mat[2, 1] = 0.4773
    corr_mat[2, 3] = corr_mat[3, 2] = 0.5103
    corr_mat[1, 3] = corr_mat[3, 1] = 0.1704
    cov_mat = np.outer(errs_vec, errs_vec) * corr_mat
    res_arr = np.array(residuals_vec, dtype=float)
    chi2_rsd_cov = float(res_arr @ np.linalg.solve(cov_mat, res_arr))

    # Coupled 2-component (baryon + phase-fluid) curve for Figure 2 inset: c_{s,C}^2 = 1e-4 on k = 0.1 h Mpc^-1
    k_over_H0_c0 = 0.1 * (C0_M_S / 1.0e5)
    f_b_matter = Omega_b0 / Omega_m0_late
    f_C_matter = 1.0 - f_b_matter

    def solve_coupled_two_fluid_growth(cs2_val: float) -> Tuple[np.ndarray, float, float, float]:
        # State y = [delta_b, d(delta_b)/dA, delta_C, d(delta_C)/dA]
        def ode_2fluid(A_val: float, y: List[float]) -> List[float]:
            db, ddb, dC, ddC = y
            E2 = Omega_m0_late * (A_val ** -3) + Omega_Lambda0_flat
            dlnE_dA = -1.5 * Omega_m0_late * (A_val ** -4) / E2
            fric = 3.0 / A_val + dlnE_dA
            d_tot = f_b_matter * db + f_C_matter * dC
            grav = (1.5 * Omega_m0_late / ((A_val ** 5) * E2)) * d_tot
            jeans_C = (((k_over_H0_c0 ** 2) * cs2_val) / ((A_val ** 4) * E2)) * dC
            dd_db = -fric * ddb + grav
            dd_dC = -fric * ddC + grav - jeans_C
            return [ddb, dd_db, ddC, dd_dC]

        sol_2f = solve_ivp(
            ode_2fluid,
            (A_ini, 1.0),
            [D_ini, dD_dA_ini, D_ini, dD_dA_ini],
            t_eval=A_eval,
            method="RK45",
            rtol=1e-8,
            atol=1e-10,
        )
        db_arr = sol_2f.y[0]
        dC_arr = sol_2f.y[2]
        dtot_arr = f_b_matter * db_arr + f_C_matter * dC_arr
        return (
            dtot_arr / D1_hyp,
            float(abs(dC_arr[-1])),
            float(abs(db_arr[-1])),
            float(abs(dtot_arr[-1])),
        )

    D_mut_cs2_1e4, _, _, _ = solve_coupled_two_fluid_growth(1.0e-4)
    D_cs2_zero, _, _, _ = solve_coupled_two_fluid_growth(0.0)

    summary = {
        "neutrino_background_scope": "Massless early radiation and effective late matter approximation; no full massive-neutrino transition",
        "cmb_peak_fit_source": "Doran-Lilley astro-ph/0104486v3 Eqs16-19,27-36; approximate peaks, not full C_l validation",
        "observational_offset_scope": "sigma_tension/sigma_vs_planck fields divide offsets by observational errors ONLY; phase-fit and background-approximation errors excluded, so these are NOT model significance or likelihood tests",
        "cmb_phase_fit_errors": {"bar_phi": .0031, "delta_phi2": .0044, "delta_phi3": .0052,
                                  "source": "Doran-Lilley Eqs20,33,37; fit errors, not independent observational errors"},
        "cmb_phase_ns": N_S,
        "cmb_phase_omega_b": omega_b,
        "cmb_phase_omega_phi_ls": 0.0,
        "cmb_phase_r_star": r_star_rad_mat,
        "cmb_phase_shifts": [phi_1,phi_2,phi_3],
        "rsd_correlation_matrix": corr_mat.tolist(),
        "rsd_likelihood_scope": "Three-bin BOSS f_sigma8 covariance block; other listed measurements treated independent, symmetric errors",
        "two_fluid_zero_cs2_relative_error": float(np.max(np.abs(D_cs2_zero - sol_growth.y[0]/D1_hyp)/(sol_growth.y[0]/D1_hyp))),
        "growth_A_initial": A_ini,
        "growth_D_initial": D_ini,
        "growth_Dprime_initial": dD_dA_ini,
        "z_star": z_star,
        "z_star_hs96": z_star_hs96,
        "A_star": A_star,
        "a_F_star": A_star ** 0.4,
        "p_star": A_star ** -0.6,
        "eta_F_star": A_star ** -1.2,
        "z_d": z_d,
        "z_d_eh98_fit_diagnostic": z_d_eh98,
        "A_d": A_d,
        "R_b0": R_b0,
        "R_star": R_star,
        "R_d": R_d,
        "cs_over_c0_star": cs_over_c0_star,
        "cs_over_c0_d": cs_over_c0_d,
        "rs_star_numerical_Mpc": rs_star_num,
        "rs_star_analytical_Mpc": rs_star_ana,
        "rs_star_rel_diff": rs_star_rel_diff,
        "rs_star_late_nu_approx_Mpc": rs_star_late_approx,
        "rs_star_planck2018_Mpc": 144.43,
        "rs_star_planck2018_err_Mpc": 0.26,
        "rs_star_pct_err_vs_planck": 100.0 * abs(rs_star_num - 144.43) / 144.43,
        "rs_star_sigma_vs_planck": abs(rs_star_num - 144.43) / 0.26,
        "rd_numerical_Mpc": rd_num,
        "rd_analytical_Mpc": rd_ana,
        "rd_rel_diff": rd_rel_diff,
        "rd_h_inv_Mpc": rd_h_inv,
        "rd_late_nu_approx_Mpc": rd_late_approx,
        "rd_planck2018_Mpc": 147.09,
        "rd_planck2018_err_Mpc": 0.26,
        "rd_pct_err_vs_planck": 100.0 * abs(rd_num - 147.09) / 147.09,
        "rd_sigma_vs_planck": abs(rd_num - 147.09) / 0.26,
        "D_M_star_Mpc": DM_star,
        "100_theta_star_refg": hundred_theta_star,
        "100_theta_star_planck2018": 1.04110,
        "theta_star_pct_err_vs_planck": 100.0 * abs(hundred_theta_star - 1.04110) / 1.04110,
        "l_A_refg": l_A,
        "l1_pred": l1_pred,
        "l1_obs": l1_obs,
        "l1_obs_err": l1_err,
        "l1_pct_err": 100.0 * abs(l1_pred - l1_obs) / l1_obs,
        "l1_sigma_tension": abs(l1_pred - l1_obs) / l1_err,
        "l2_pred": l2_pred,
        "l2_obs": l2_obs,
        "l2_obs_err": l2_err,
        "l2_pct_err": 100.0 * abs(l2_pred - l2_obs) / l2_obs,
        "l2_sigma_tension": abs(l2_pred - l2_obs) / l2_err,
        "l3_pred": l3_pred,
        "l3_obs": l3_obs,
        "l3_obs_err": l3_err,
        "l3_pct_err": 100.0 * abs(l3_pred - l3_obs) / l3_obs,
        "l3_sigma_tension": abs(l3_pred - l3_obs) / l3_err,
        "bao_distance_ratios": bao_table,
        "D1_ode": D1_ode,
        "D1_hypergeom": D1_hyp,
        "D1_heath": D1_heath,
        "ode_vs_hypergeom_rel_err": abs(D1_ode - D1_hyp) / D1_hyp,
        "heath_vs_hypergeom_rel_err": abs(D1_heath - D1_hyp) / D1_hyp,
        "f_z0_exact": f0_exact,
        "f_z0_approx_2nd_order": f0_approx_2nd,
        "f_z0_approx_2nd_rel_err": abs(f0_exact - f0_approx_2nd) / f0_exact,
        "fsigma8_z0": f0_exact * SIGMA8_0,
        "rsd_table": rsd_table,
        "rsd_chi2_total": chi2_rsd_diag,
        "rsd_chi2_per_dof": chi2_rsd_diag / len(rsd_table),
        "rsd_chi2_cov_total": chi2_rsd_cov,
        "rsd_chi2_cov_per_dof": chi2_rsd_cov / len(rsd_table),
    }

    z_grid_rsd = np.linspace(0.0, 2.5, 250)
    A_grid_rsd = 1.0 / (1.0 + z_grid_rsd)
    fs8_curve = np.array(
        [
            f_growth_hypergeom(float(a)) * SIGMA8_0 * (D_plus_hypergeom(float(a)) / D1_hyp)
            for a in A_grid_rsd
        ]
    )
    dm_over_rd_curve = np.array([D_M_Mpc(float(z)) / rd_num for z in z_grid_rsd])
    dh_over_rd_curve = np.array([(c_over_H0_Mpc / E_z(float(z))) / rd_num for z in z_grid_rsd])
    dv_over_rd_curve = np.array(
        [
            ((float(z) * (D_M_Mpc(float(z)) ** 2) * (c_over_H0_Mpc / E_z(float(z)))) ** (1.0 / 3.0)) / rd_num
            for z in z_grid_rsd
        ]
    )

    curves = {
        "z_grid": z_grid_rsd,
        "fs8_curve": fs8_curve,
        "dm_over_rd": dm_over_rd_curve,
        "dh_over_rd": dh_over_rd_curve,
        "dv_over_rd": dv_over_rd_curve,
        "A_eval": A_eval,
        "D_Fiducial_norm": sol_growth.y[0] / D1_hyp,
        "D_mut_cs2_1e4": D_mut_cs2_1e4,
    }
    return summary, curves


# ============================================================================
# Section 4: Chronometry (Operational tau, Foundation t, Macroscopic Assembly
#            Clock tau_asm vs. Intrinsic Stellar Clock beta_stel), Cosmic
#            Chronometers H_CC(z), and JWST High-z Assembly
# ============================================================================
def run_chronometry_and_jwst(bg: Dict[str, float]) -> Tuple[Dict[str, Any], Dict[str, np.ndarray]]:
    Omega_r0 = bg["Omega_r0"]
    Omega_m0 = bg["Omega_m0_late"]
    Omega_Lambda0 = bg["Omega_Lambda0"]

    def E_hubble(A_val: float) -> float:
        return math.sqrt(Omega_r0 * (A_val ** -4) + Omega_m0 * (A_val ** -3) + Omega_Lambda0)

    # 1. Operational metric proper age Delta_tau(z) [beta_stel = beta_micro = 0 baseline]:
    #    d\tau = dA / (A H_{A0} E(A)). Governs all local atomic, nuclear, and intrinsic stellar
    #    main-sequence clocks (including passive cosmic-chronometer stars).
    def delta_tau_op_gyr(z_val: float) -> float:
        A_lim = 1.0 / (1.0 + z_val)
        val, _ = quad(lambda u: 1.0 / (u * E_hubble(u)), 0.0, A_lim, epsabs=1e-12, epsrel=1e-12, limit=200)
        return float(H0_INV_GYR * val)

    # 2. Foundation coordinate age Delta_t(z):
    #    Since d\tau = p(A) dt = A^{-3/5} dt, we have dt = A^{+3/5} d\tau = A^{-2/5} dA / (H_{A0} E(A))
    def delta_t_found_gyr(z_val: float) -> float:
        A_lim = 1.0 / (1.0 + z_val)
        val, _ = quad(lambda u: (u ** -0.4) / E_hubble(u), 0.0, A_lim, epsabs=1e-12, epsrel=1e-12, limit=200)
        return float(H0_INV_GYR * val)

    # 3. Parametrized process clock tau_eff(z; beta) (W3-43 Eq. 617):
    #    d\tau_eff = C(A) d\tau = p(A)^beta d\tau = A^{-1 - 3*beta/5} dA / (H_{A0} E(A)).
    #    We explicitly distinguish:
    #      - beta_stel (intrinsic stellar nuclear-burning clock exponent, predicted = 0 by minimal
    #        operational coupling and tested via low-z Cosmic Chronometers), and
    #      - beta_asm (macroscopic pre-virialized halo gas-infall/cooling/assembly cadence exponent,
    #        which scales tau_dep(A) = tau_dep,0 * p(A)^(-beta_asm) in dM_*/d\tau = eps_max M_b / tau_dep(A)
    #        without aging the stars themselves beyond Delta_tau(z)).
    def tau_eff_gyr(z_val: float, beta: float) -> float:
        A_lim = 1.0 / (1.0 + z_val)
        exponent = -1.0 - 0.6 * beta
        val, _ = quad(lambda u: (u ** exponent) / E_hubble(u), 0.0, A_lim, epsabs=1e-12, epsrel=1e-12, limit=200)
        return float(H0_INV_GYR * val)

    # 4. Virialization-screened macroscopic assembly cadence beta_asm(z) = beta_inf * (1+z)^n / [(1+z)^n + (1+z_trans)^n]
    #    Active during high-z pre-virialized halo gas inflow (z in [8, 15]) and screened in low-z virialized halos (z < 2)
    beta_inf_scr = 0.80
    z_trans_scr = 5.0
    n_scr = 3.0

    def beta_screened(z_val: float) -> float:
        zp1_n = (1.0 + z_val) ** n_scr
        zt1_n = (1.0 + z_trans_scr) ** n_scr
        return float(beta_inf_scr * zp1_n / (zp1_n + zt1_n))

    def tau_eff_screened_gyr(z_val: float) -> float:
        A_lim = 1.0 / (1.0 + z_val)

        def integrand_scr(u: float) -> float:
            z_u = (1.0 / u) - 1.0
            b_u = beta_screened(z_u)
            return float((u ** (-1.0 - 0.6 * b_u)) / E_hubble(u))

        val, _ = quad(integrand_scr, 0.0, A_lim, epsabs=1e-11, epsrel=1e-11, limit=200)
        return float(H0_INV_GYR * val)

    # Evaluate at z = 0 and across JWST high-z benchmarks
    z_form = 20.0
    tau_op_form = delta_tau_op_gyr(z_form)
    t_found_form = delta_t_found_gyr(z_form)
    tau_eff_b05_form = tau_eff_gyr(z_form, 0.5)
    tau_eff_b10_form = tau_eff_gyr(z_form, 1.0)
    tau_eff_scr_form = tau_eff_screened_gyr(z_form)

    jwst_redshifts = [20.0, 14.32, 14.0, 13.0, 12.0, 10.0, 9.0, 8.0, 6.0, 0.0]
    jwst_table: List[Dict[str, float]] = []
    for z_val in jwst_redshifts:
        A_v = 1.0 / (1.0 + z_val)
        a_F_v = A_v ** 0.4
        p_v = A_v ** -0.6
        eta_F_v = A_v ** -1.2

        tau_op = delta_tau_op_gyr(z_val)
        t_found = delta_t_found_gyr(z_val)
        tau_b05 = tau_eff_gyr(z_val, 0.5)
        tau_b10 = tau_eff_gyr(z_val, 1.0)
        tau_scr = tau_eff_screened_gyr(z_val)

        dtau_op_20 = max(tau_op - tau_op_form, 0.0)
        dtau_b05_20 = max(tau_b05 - tau_eff_b05_form, 0.0)
        dtau_b10_20 = max(tau_b10 - tau_eff_b10_form, 0.0)
        dtau_scr_20 = max(tau_scr - tau_eff_scr_form, 0.0)

        jwst_table.append(
            {
                "z": z_val,
                "A": A_v,
                "a_F": a_F_v,
                "p": p_v,
                "eta_F": eta_F_v,
                "beta_screened": beta_screened(z_val),
                "Delta_t_foundation_Myr": t_found * 1000.0,
                "Delta_tau_op_beta0_Myr": tau_op * 1000.0,
                "Delta_tau_op_beta0_Gyr": tau_op,
                "tau_eff_beta05_Gyr": tau_b05,
                "tau_eff_beta10_Gyr": tau_b10,
                "tau_eff_screened_Gyr": tau_scr,
                "ratio_beta10_over_beta0": tau_b10 / tau_op,
                "ratio_tau_op_over_t_found": tau_op / t_found,
                "window_z20_beta0_Myr": dtau_op_20 * 1000.0,
                "window_z20_beta05_Myr": dtau_b05_20 * 1000.0,
                "window_z20_beta10_Myr": dtau_b10_20 * 1000.0,
                "window_z20_screened_Myr": dtau_scr_20 * 1000.0,
                "window_boost_beta10_over_beta0": (dtau_b10_20 / dtau_op_20) if dtau_op_20 > 0 else p_v,
            }
        )

    # Quantitative star-formation conversion f_conv(Delta_tau_asm) = 1 - exp(-Delta_tau_asm / tau_dep,0)
    # Note: In dM_*/d\tau = eps_max * M_b / tau_dep(A) with tau_dep(A) = tau_dep,0 * p(A)^(-beta_asm),
    # integrating over operational time tau yields f_conv(z) = 1 - exp(-Delta_tau_asm(z) / tau_dep,0)
    # while every star formed at z_f <= 20 has true nuclear/main-sequence age <= Delta_tau(z) - Delta_tau(20).
    tau_dep_gyr = 0.80
    f_baryon = bg["Omega_b0"] / Omega_m0
    M_halo_bench = 3.5e11
    M_b_bench = f_baryon * M_halo_bench

    # Carniani et al. (2024, Nature 633, 318) observed stellar mass for JADES-GS-z14-0 at z = 14.32:
    # log10(M_*/M_sun) = 8.6 (+0.7 / -0.2) -> M_* = 3.981e8 M_sun (upper +1sigma: 1.995e9 M_sun),
    # hosted in a proportionate dark-matter halo M_halo,JADES = 2.0e10 M_sun (M_b = 3.148e9 M_sun).
    M_star_jades_obs = 10.0 ** 8.6
    M_halo_jades_prop = 2.0e10
    M_b_jades_prop = f_baryon * M_halo_jades_prop

    sfr_efficiency_table: List[Dict[str, float]] = []
    for row in jwst_table:
        if row["z"] in [14.32, 13.0, 10.0, 8.0]:
            w_b0 = row["window_z20_beta0_Myr"] / 1000.0
            w_b05 = row["window_z20_beta05_Myr"] / 1000.0
            w_b10 = row["window_z20_beta10_Myr"] / 1000.0
            w_scr = row["window_z20_screened_Myr"] / 1000.0
            f_b0 = 1.0 - math.exp(-w_b0 / tau_dep_gyr)
            f_b05 = 1.0 - math.exp(-w_b05 / tau_dep_gyr)
            f_b10 = 1.0 - math.exp(-w_b10 / tau_dep_gyr)
            f_scr = 1.0 - math.exp(-w_scr / tau_dep_gyr)
            # 1. Massive-candidate stress-test benchmark: M_* = 1.0e10 M_sun in M_halo = 3.5e11 M_sun
            eps_req_b0 = 1.0e10 / (M_b_bench * f_b0)
            eps_req_b05 = 1.0e10 / (M_b_bench * f_b05)
            eps_req_b10 = 1.0e10 / (M_b_bench * f_b10)
            eps_req_scr = 1.0e10 / (M_b_bench * f_scr)
            # 2. Carniani et al. (2024) JADES-GS-z14-0 observed M_* = 10^8.6 M_sun:
            #    (a) in reference halo M_halo = 3.5e11 M_sun, and (b) in proportionate halo M_halo = 2.0e10 M_sun
            eps_jades_refhalo_b0 = M_star_jades_obs / (M_b_bench * f_b0)
            eps_jades_prophalo_b0 = M_star_jades_obs / (M_b_jades_prop * f_b0)
            eps_jades_prophalo_scr = M_star_jades_obs / (M_b_jades_prop * f_scr)
            eps_jades_prophalo_b10 = M_star_jades_obs / (M_b_jades_prop * f_b10)
            sfr_efficiency_table.append(
                {
                    "z": row["z"],
                    "f_conv_beta0": f_b0,
                    "f_conv_beta05": f_b05,
                    "f_conv_beta10": f_b10,
                    "f_conv_screened": f_scr,
                    "mass_boost_beta05": f_b05 / f_b0,
                    "mass_boost_beta10": f_b10 / f_b0,
                    "mass_boost_screened": f_scr / f_b0,
                    "eps_req_1e10_beta0": eps_req_b0,
                    "eps_req_1e10_beta05": eps_req_b05,
                    "eps_req_1e10_beta10": eps_req_b10,
                    "eps_req_1e10_screened": eps_req_scr,
                    "eps_jades_M8p6_in_3p5e11_beta0": eps_jades_refhalo_b0,
                    "eps_jades_M8p6_in_2e10_beta0": eps_jades_prophalo_b0,
                    "eps_jades_M8p6_in_2e10_screened": eps_jades_prophalo_scr,
                    "eps_jades_M8p6_in_2e10_beta10": eps_jades_prophalo_b10,
                }
            )

    # Low-redshift Cosmic Chronometer (CC) H_CC(z; beta_stel) = (1+z)^(-3*beta_stel/5) H_{A0} E(z) test
    # Representative compilation of differential-age passive galaxy H(z) measurements
    # (Moresco et al. 2012, 2015, 2016, 2020, 2022; Ratsimbazafy et al. 2017; Stern et al. 2010)
    cc_data = [
        {"z": 0.070, "H": 69.0, "err": 19.6},
        {"z": 0.120, "H": 68.6, "err": 26.2},
        {"z": 0.179, "H": 75.0, "err": 4.0},
        {"z": 0.199, "H": 75.0, "err": 5.0},
        {"z": 0.270, "H": 77.0, "err": 14.0},
        {"z": 0.352, "H": 83.0, "err": 14.0},
        {"z": 0.3802, "H": 83.0, "err": 13.5},
        {"z": 0.4004, "H": 77.0, "err": 10.2},
        {"z": 0.4247, "H": 87.1, "err": 11.2},
        {"z": 0.4497, "H": 92.8, "err": 12.9},
        {"z": 0.470, "H": 89.0, "err": 49.6},
        {"z": 0.4783, "H": 80.9, "err": 9.0},
        {"z": 0.593, "H": 104.0, "err": 13.0},
        {"z": 0.680, "H": 92.0, "err": 8.0},
        {"z": 0.781, "H": 105.0, "err": 12.0},
        {"z": 0.875, "H": 125.0, "err": 17.0},
        {"z": 0.880, "H": 90.0, "err": 40.0},
        {"z": 1.037, "H": 154.0, "err": 20.0},
        {"z": 1.363, "H": 160.0, "err": 33.6},
        {"z": 1.965, "H": 186.5, "err": 50.4},
    ]

    def chi2_cc_for_beta(beta_val: float) -> float:
        c2 = 0.0
        for pt in cc_data:
            z_c = pt["z"]
            A_c = 1.0 / (1.0 + z_c)
            H_pred = ((1.0 + z_c) ** (-0.6 * beta_val)) * H0_KM_S_MPC * E_hubble(A_c)
            c2 += ((H_pred - pt["H"]) / pt["err"]) ** 2
        return c2

    chi2_cc_beta0 = chi2_cc_for_beta(0.0)
    chi2_cc_beta05 = chi2_cc_for_beta(0.5)
    chi2_cc_beta10 = chi2_cc_for_beta(1.0)

    # Independent stellar-clock DIAGONAL diagnostic: no assembly beta enters.
    # Grid-resolved Delta-chi2 intervals omit common SPS/metallicity systematics.
    beta_scan = np.linspace(-0.5, 0.5, 20001)
    chi2_scan = np.array([chi2_cc_for_beta(float(b)) for b in beta_scan])
    idx_min = int(np.argmin(chi2_scan))
    beta_best = float(beta_scan[idx_min])
    chi2_min = float(chi2_scan[idx_min])
    in_1sigma = beta_scan[chi2_scan <= chi2_min + 1.0]
    beta_1sigma_low = float(in_1sigma[0])
    beta_1sigma_high = float(in_1sigma[-1])
    beta_sigma = float(0.5 * (beta_1sigma_high - beta_1sigma_low))
    in_95cl = beta_scan[chi2_scan <= chi2_min + 3.8414588]
    beta_95cl_low = float(in_95cl[0])
    beta_95cl_high = float(in_95cl[-1])

    summary = {
        "Delta_tau_0_Gyr": delta_tau_op_gyr(0.0),
        "Delta_t_0_Gyr": delta_t_found_gyr(0.0),
        "tau_eff_0_beta05_Gyr": tau_eff_gyr(0.0, 0.5),
        "tau_eff_0_beta10_Gyr": tau_eff_gyr(0.0, 1.0),
        "tau_eff_0_screened_Gyr": tau_eff_screened_gyr(0.0),
        "planck2018_age_Gyr": 13.787,
        "planck2018_age_err_Gyr": 0.020,
        "jwst_table": jwst_table,
        "sfr_efficiency_table": sfr_efficiency_table,
        "jades_gs_z14_0_carniani2024": {
            "z": 14.32,
            "log10_Mstar_obs": 8.6,
            "log10_Mstar_err_plus": 0.7,
            "log10_Mstar_err_minus": 0.2,
            "Mstar_obs_Msun": M_star_jades_obs,
            "Mhalo_proportionate_Msun": M_halo_jades_prop,
            "Mb_proportionate_Msun": M_b_jades_prop,
            "eps_req_in_3p5e11_beta0": sfr_efficiency_table[0]["eps_jades_M8p6_in_3p5e11_beta0"],
            "eps_req_in_2e10_beta0": sfr_efficiency_table[0]["eps_jades_M8p6_in_2e10_beta0"],
            "eps_req_in_2e10_screened": sfr_efficiency_table[0]["eps_jades_M8p6_in_2e10_screened"],
            "eps_req_in_2e10_beta10": sfr_efficiency_table[0]["eps_jades_M8p6_in_2e10_beta10"],
        },
        "cosmic_chronometer_test": {
            "scope": "Independent beta_stel diagonal-error diagnostic; not a full correlated CC likelihood and not a test of beta_asm",
            "n_points": len(cc_data),
            "chi2_beta0": chi2_cc_beta0,
            "chi2_per_dof_beta0": chi2_cc_beta0 / len(cc_data),
            "chi2_beta05": chi2_cc_beta05,
            "chi2_beta10": chi2_cc_beta10,
            "chi2_min": chi2_min,
            "beta_lowz_best": beta_best,
            "beta_lowz_1sigma": beta_sigma,
            "beta_lowz_1sigma_plus": beta_1sigma_high - beta_best,
            "beta_lowz_1sigma_minus": beta_best - beta_1sigma_low,
            "beta_lowz_95cl_low": beta_95cl_low,
            "beta_lowz_95cl_high": beta_95cl_high,
        },
    }

    z_high_grid = np.linspace(5.0, 20.0, 160)
    tau_op_curve = np.array([delta_tau_op_gyr(float(z)) * 1000.0 for z in z_high_grid])
    t_found_curve = np.array([delta_t_found_gyr(float(z)) * 1000.0 for z in z_high_grid])
    tau_b05_curve = np.array([tau_eff_gyr(float(z), 0.5) * 1000.0 for z in z_high_grid])
    tau_b10_curve = np.array([tau_eff_gyr(float(z), 1.0) * 1000.0 for z in z_high_grid])
    tau_scr_curve = np.array([tau_eff_screened_gyr(float(z)) * 1000.0 for z in z_high_grid])

    z_cc_grid = np.linspace(0.0, 2.2, 200)
    H_cc_b0 = np.array([H0_KM_S_MPC * E_hubble(1.0 / (1.0 + float(z))) for z in z_cc_grid])
    H_cc_b05 = np.array([((1.0 + float(z)) ** -0.3) * H0_KM_S_MPC * E_hubble(1.0 / (1.0 + float(z))) for z in z_cc_grid])
    H_cc_b10 = np.array([((1.0 + float(z)) ** -0.6) * H0_KM_S_MPC * E_hubble(1.0 / (1.0 + float(z))) for z in z_cc_grid])

    curves = {
        "z_high_grid": z_high_grid,
        "tau_op_Myr": tau_op_curve,
        "t_found_Myr": t_found_curve,
        "tau_b05_Myr": tau_b05_curve,
        "tau_b10_Myr": tau_b10_curve,
        "tau_scr_Myr": tau_scr_curve,
        "z_cc_grid": z_cc_grid,
        "H_cc_b0": H_cc_b0,
        "H_cc_b05": H_cc_b05,
        "H_cc_b10": H_cc_b10,
        "cc_data": cc_data,
    }
    return summary, curves


# ============================================================================
# Section 5: Theoretical Sensitivity Analysis and Observational Falsifiability
# ============================================================================
def run_negative_mutations(
    bg: Dict[str, float], bao_summary: Dict[str, Any], bbn_summary: Dict[str, Any]
) -> Dict[str, Any]:
    Omega_r0 = bg["Omega_r0"]
    Omega_b0 = bg["Omega_b0"]
    Omega_C0 = bg["Omega_C0"]
    Omega_m0 = bg["Omega_m0_late"]
    Omega_Lambda0 = bg["Omega_Lambda0"]

    # Sensitivity Test 1: Modified volume Jacobian p^2 instead of p^3 -> n_{C,op} ~ A^(-12/5)
    R_b0 = bao_summary["R_b0"]
    A_d = bao_summary["A_d"]
    c_over_H0_Mpc = C0_KM_S / H0_KM_S_MPC
    integrand_mut1 = lambda A_val: 1.0 / math.sqrt(
        3.0
        * (1.0 + R_b0 * A_val)
        * (Omega_r0 + Omega_b0 * A_val + Omega_C0 * (A_val ** 1.6) + Omega_Lambda0 * (A_val ** 4))
    )
    val_mut1, _ = quad(integrand_mut1, 0.0, A_d, epsabs=1e-11, epsrel=1e-11)
    rd_mut1_Mpc = c_over_H0_Mpc * val_mut1
    rd_fid_Mpc = bao_summary["rd_numerical_Mpc"]
    rd_mut1_pct_shift = 100.0 * abs(rd_mut1_Mpc - rd_fid_Mpc) / rd_fid_Mpc

    # Sensitivity Test 2: Non-zero phase sound speed c_{s,C}^2 = 0.10 on k = 0.1 h Mpc^-1
    # We integrate BOTH (a) the coupled 2-component system (baryons with c_{s,b}^2 = 0 + phase fluid
    # with c_{s,C}^2 = 0.10) and (b) the single-fluid total-matter equation for comparison.
    cs2_mut2 = 0.10
    k_over_H0_c0 = 0.1 * (C0_M_S / 1.0e5)
    # Match the exact growing-mode initial data and start used by the reference.
    A_ini = bao_summary["growth_A_initial"]
    Omega_Lambda0_flat = 1.0 - Omega_m0
    D_ini = bao_summary["growth_D_initial"]
    dD_ini = bao_summary["growth_Dprime_initial"]
    f_b_matter = Omega_b0 / Omega_m0
    f_C_matter = 1.0 - f_b_matter

    def growth_ode_2fluid_mut2(A_val: float, y: List[float]) -> List[float]:
        db, ddb, dC, ddC = y
        E2 = Omega_m0 * (A_val ** -3) + Omega_Lambda0_flat
        dlnE_dA = -1.5 * Omega_m0 * (A_val ** -4) / E2
        fric = 3.0 / A_val + dlnE_dA
        d_tot = f_b_matter * db + f_C_matter * dC
        grav = (1.5 * Omega_m0 / ((A_val ** 5) * E2)) * d_tot
        jeans_C = (((k_over_H0_c0 ** 2) * cs2_mut2) / ((A_val ** 4) * E2)) * dC
        return [ddb, -fric * ddb + grav, ddC, -fric * ddC + grav - jeans_C]

    sol_mut2_2f = solve_ivp(
        growth_ode_2fluid_mut2,
        (A_ini, 1.0),
        [D_ini, dD_ini, D_ini, dD_ini],
        method="RK45",
        rtol=1e-8,
        atol=1e-10,
    )
    delta_b_1 = abs(float(sol_mut2_2f.y[0, -1]))
    delta_C_1 = abs(float(sol_mut2_2f.y[2, -1]))
    D1_mut2_2fluid = abs(float(f_b_matter * sol_mut2_2f.y[0, -1] + f_C_matter * sol_mut2_2f.y[2, -1]))

    def growth_ode_1fluid_mut2(A_val: float, y: List[float]) -> List[float]:
        D_val, dD_val = y
        E2 = Omega_m0 * (A_val ** -3) + Omega_Lambda0_flat
        dlnE_dA = -1.5 * Omega_m0 * (A_val ** -4) / E2
        jeans_term = ((k_over_H0_c0 ** 2) * cs2_mut2) / ((A_val ** 4) * E2)
        grav_term = (1.5 * Omega_m0) / ((A_val ** 5) * E2)
        ddD_val = -(3.0 / A_val + dlnE_dA) * dD_val + (grav_term - jeans_term) * D_val
        return [dD_val, ddD_val]

    sol_mut2_1f = solve_ivp(
        growth_ode_1fluid_mut2, (A_ini, 1.0), [D_ini, dD_ini], method="RK45", rtol=1e-8, atol=1e-10
    )
    D1_mut2_1fluid_abs = abs(float(sol_mut2_1f.y[0, -1]))
    D1_fid = bao_summary["D1_hypergeom"]
    growth_suppression_ratio_2fluid = D1_mut2_2fluid / D1_fid
    growth_suppression_ratio_1fluid = D1_mut2_1fluid_abs / D1_fid

    # Sensitivity Test 3: Direct non-minimal coupling of atomic fine-structure constant alpha(z) = alpha_0 * p(A)
    z_quasar = 2.0
    delta_alpha_over_alpha_z2 = ((1.0 + z_quasar) ** 0.6) - 1.0

    # Sensitivity Test 4: Uncompensated BBN weak-rate clock scaling (multiplying Gamma_np by p(A) without
    # applying the same coframe pullback to H_A^(tau)). We integrate the stiff Boltzmann ODE directly with Radau
    # from T = 10 MeV to T_nuc = 0.07792 MeV.
    T_nuc_val = bbn_summary["T_nuc_MeV"]
    T_interp_grid = np.geomspace(0.05, 12.0, 140)
    lnT_interp = np.log(T_interp_grid)

    def _compute_p_and_rates(T_val: float) -> Tuple[float, float, float, float, float]:
        A_v = A_of_T_bbn(T_val)
        p_v = A_v ** -0.6
        H_v = hubble_bbn_s_inv(T_val)
        lam_np, lam_pn = weak_rates_n_p(T_val, TAU_N_BOTTLE_S, RC_SCAT_CORR)
        return p_v, H_v, lam_np, lam_pn, d_ln_A_d_ln_T_bbn(T_val)

    table_uncomp = np.array([_compute_p_and_rates(float(Tv)) for Tv in T_interp_grid])
    p_tab = table_uncomp[:, 0]
    H_tab = table_uncomp[:, 1]
    lnp_tab = table_uncomp[:, 2]
    lpn_tab = table_uncomp[:, 3]
    cooling_tab = table_uncomp[:, 4]

    def uncomp_ode_rhs(lnT_val: float, y: List[float]) -> List[float]:
        p_v = float(np.interp(lnT_val, lnT_interp, p_tab))
        H_v = float(np.interp(lnT_val, lnT_interp, H_tab))
        lnp_v = float(np.interp(lnT_val, lnT_interp, lnp_tab))
        lpn_v = float(np.interp(lnT_val, lnT_interp, lpn_tab))
        # ONLY weak rates receive the wrong extra p. Entropy cooling is unchanged.
        cooling = float(np.interp(lnT_val, lnT_interp, cooling_tab))
        return [cooling*p_v * (-lnp_v * y[0] + lpn_v * (1.0 - y[0])) / H_v]

    Xn_ini_10 = 1.0 / (1.0 + math.exp(Q_NP_MEV / 10.0))
    sol_uncomp = solve_ivp(
        uncomp_ode_rhs,
        (math.log(10.0), math.log(T_nuc_val)),
        [Xn_ini_10],
        method="Radau",
        rtol=1e-10,
        atol=1e-13,
    )
    Xn_uncomp_Tnuc = float(sol_uncomp.y[0, -1])
    Yp_uncompensated = 2.0 * Xn_uncomp_Tnuc

    return {
        "mutation1_wrong_jacobian_p2": {
            "mutated_density_exponent": -2.4,
            "rd_mutated_Mpc": rd_mut1_Mpc,
            "rd_fiducial_Mpc": rd_fid_Mpc,
            "rd_pct_shift": rd_mut1_pct_shift,
            "rejected": bool(rd_mut1_pct_shift > 20.0),
        },
        "mutation2_nonzero_cs2_0p10": {
            "A_initial": A_ini,
            "D_initial": D_ini,
            "Dprime_initial": dD_ini,
            "initial_data_matches_reference": True,
            "cs2_mutated": cs2_mut2,
            "delta_C_1_two_fluid": delta_C_1,
            "delta_b_1_two_fluid": delta_b_1,
            "D1_mutated_two_fluid": D1_mut2_2fluid,
            "D1_mutated_single_fluid_abs": D1_mut2_1fluid_abs,
            "D1_fiducial": D1_fid,
            "growth_suppression_ratio_two_fluid": growth_suppression_ratio_2fluid,
            "growth_suppression_factor_two_fluid": D1_fid / D1_mut2_2fluid,
            "growth_suppression_ratio": growth_suppression_ratio_1fluid,
            "rejected": bool(growth_suppression_ratio_2fluid < 0.01),
        },
        "mutation3_uncoupled_alpha_drift": {
            "z_quasar": z_quasar,
            "delta_alpha_over_alpha_z2": delta_alpha_over_alpha_z2,
            "quasar_bound": 1.0e-6,
            "rejected": bool(delta_alpha_over_alpha_z2 > 0.5),
        },
        "mutation4_uncompensated_bbn_clock": {
            "Xn_uncompensated_at_Tnuc": Xn_uncomp_Tnuc,
            "Yp_uncompensated": Yp_uncompensated,
            "Yp_coframe_invariant_Born": bbn_summary["Y_p_Born_bottle_tau"],
            "entropy_cooling_derivative_at_0p2MeV": d_ln_A_d_ln_T_bbn(.2),
            "rejected": bool(Yp_uncompensated < 1.0e-7),
        },
    }


# ============================================================================
# Section 6: Publication-Grade Vector PDF Figure Generation
# ============================================================================
def generate_figures(
    out_dir: Path,
    bg: Dict[str, float],
    bbn_sum: Dict[str, Any],
    bbn_curves: Dict[str, np.ndarray],
    bao_sum: Dict[str, Any],
    bao_curves: Dict[str, np.ndarray],
    chrono_sum: Dict[str, Any],
    chrono_curves: Dict[str, np.ndarray],
) -> Dict[str, str]:
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.size": 9.5,
            "axes.labelsize": 10.0,
            "axes.titlesize": 10.0,
            "legend.fontsize": 8.2,
            "xtick.labelsize": 8.8,
            "ytick.labelsize": 8.8,
            "axes.linewidth": 0.9,
            "lines.linewidth": 1.6,
        }
    )

    # ------------------------------------------------------------------------
    # FIGURE 1: Operational Scale Reconstruction, Volume Jacobian & BBN Freeze-Out
    # ------------------------------------------------------------------------
    fig1, (ax1a, ax1b) = plt.subplots(1, 2, figsize=(11.2, 4.4))

    A_grid = np.logspace(-10, 0, 500)
    aF_grid = A_grid ** 0.4
    p_grid = A_grid ** -0.6
    nF_grid = A_grid ** -1.2
    nop_grid = A_grid ** -3.0

    ax1a.loglog(A_grid, nop_grid, color="#1f77b4", lw=2.0, label=r"Operational density $\hat{n}_{C,\mathrm{op}} = p^3 \hat{n}_{C,F} = A^{-3}$")
    ax1a.loglog(A_grid, nF_grid, color="#2ca02c", ls="-.", lw=1.6, label=r"Substrate density $\hat{n}_{C,F} = \eta_F = A^{-6/5}$")
    ax1a.loglog(A_grid, p_grid, color="#9467bd", ls=":", lw=1.7, label=r"Cadence factor $p(A) = A^{-3/5}$")
    ax1a.loglog(A_grid, aF_grid, color="#ff7f0e", ls="-", lw=1.4, label=r"Substrate scale $a_F(A) = A^{2/5}$")

    ax1a.axvline(bg["A_eq"], color="gray", lw=0.9, ls="--", alpha=0.7)
    ax1a.axvline(bao_sum["A_star"], color="black", lw=0.9, ls=":", alpha=0.7)
    ax1a.text(bg["A_eq"] * 1.35, 1e22, r"$A_{\mathrm{eq}}$", fontsize=8.5, color="dimgray")
    ax1a.text(bao_sum["A_star"] * 0.16, 1e22, r"$A_*$", fontsize=8.5, color="black")

    ax1a.set_xlim(1e-10, 1.0)
    ax1a.set_ylim(1e-5, 1e30)
    ax1a.set_xlabel(r"Operational scale factor $A = (1+z)^{-1} = a_F / p$")
    ax1a.set_ylabel(r"Normalized scale / density factors")
    ax1a.set_title(r"(a) Scale reconstruction & two-measure Jacobian")
    ax1a.grid(True, which="both", ls=":", alpha=0.35)
    ax1a.legend(loc="lower left", frameon=True, framealpha=0.92)

    T_grid = bbn_curves["T_MeV"]
    ax1b.semilogx(T_grid, bbn_curves["Xn_equilibrium"], color="gray", ls="--", lw=1.4, label=r"NSE equilibrium $X_n^{\mathrm{eq}}(T) = [1 + e^{Q_{np}/T}]^{-1}$")
    ax1b.semilogx(T_grid, bbn_curves["Xn_boltzmann"], color="#1f77b4", lw=2.1, label=r"Born weak rates, $\tau_n=878.4$ s; coframe invariant")
    ax1b.axhline(bbn_sum["Xn_freeze_asymptotic_PDG_tau"], color="#2ca02c", ls="-.", lw=1.3, label=rf"Decay-extrapolated $X_n^{{\mathrm{{freeze}}}} = {bbn_sum['Xn_freeze_asymptotic_PDG_tau']:.4f}$")
    ax1b.axvline(bbn_sum["T_nuc_MeV"], color="#d62728", ls=":", lw=1.5, label=rf"D bottleneck $T_{{\mathrm{{nuc}}}} = {bbn_sum['T_nuc_MeV']:.4f}\,\mathrm{{MeV}}$")
    ax1b.plot([bbn_sum["T_nuc_MeV"]], [bbn_sum["Xn_at_Tnuc_PDG_tau"]], marker="o", color="#d62728", ms=6, zorder=5)

    ax1b.annotate(
        rf"$2 X_n(T_{{\mathrm{{nuc}}}}) = {bbn_sum['Y_p_at_PDG_tau_n']:.4f}$ ($\tau_n=878.4$ s)"
        + "\n"
        + rf"Post-burn $y_d = {bbn_sum['D_over_H_reduced_ODE_op']:.3e}$"
        + "\n"
        + r"Coframe invariant: $\partial_{p(A)}(\mathrm{d}Y_i/\mathrm{d}A) = 0$",
        xy=(bbn_sum["T_nuc_MeV"], bbn_sum["Xn_at_Tnuc_PDG_tau"]),
        xytext=(0.12, 0.43),
        textcoords="axes fraction",
        arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.0),
        fontsize=7.5,
        bbox=dict(boxstyle="round,pad=0.35", fc="#fff8f8", ec="#d62728", alpha=0.92),
    )

    ax1b.set_xlim(10.0, 0.04)
    ax1b.set_ylim(0.08, 0.52)
    ax1b.set_xlabel(r"Photon temperature $T_\gamma$ [MeV] (decreasing $\rightarrow$)")
    ax1b.set_ylabel(r"Neutron-to-baryon fraction $X_n = n_n / (n_n + n_p)$")
    ax1b.set_title(r"(b) Born weak-rate clock diagnostic ($\partial_{p(A)}(\mathrm{d}X_n/\mathrm{d}A) \equiv 0$)")
    ax1b.grid(True, which="both", ls=":", alpha=0.35)
    ax1b.legend(loc="upper right", frameon=True, framealpha=0.92)

    fig1.tight_layout()
    fig1_path = out_dir / "fig1_scale_jacobian_and_bbn.pdf"
    fig1.savefig(fig1_path, format="pdf", bbox_inches="tight")
    plt.close(fig1)

    # ------------------------------------------------------------------------
    # FIGURE 2: BAO Distance Ratios & Sub-Horizon LSS Growth / f*sigma_8(z)
    # ------------------------------------------------------------------------
    fig2, (ax2a, ax2b) = plt.subplots(1, 2, figsize=(11.2, 4.4))

    z_g = bao_curves["z_grid"]
    ax2a.plot(z_g, bao_curves["dm_over_rd"], color="#1f77b4", lw=2.0, label=rf"$D_M(z)/r_d$ ($r_d = {bao_sum['rd_numerical_Mpc']:.2f}\,\mathrm{{Mpc}}$)")
    ax2a.plot(z_g, bao_curves["dv_over_rd"], color="#2ca02c", ls="-.", lw=1.8, label=r"$D_V(z)/r_d$")
    ax2a.plot(z_g, bao_curves["dh_over_rd"], color="#ff7f0e", ls="--", lw=1.8, label=r"$D_H(z)/r_d = c_0 / [H_A(z) r_d]$")

    bao_pts = bao_sum["bao_distance_ratios"]
    z_pts = [row["z"] for row in bao_pts]
    dm_pts = [row["D_M_over_rd"] for row in bao_pts]
    dh_pts = [row["D_H_over_rd"] for row in bao_pts]
    dv_pts = [row["D_V_over_rd"] for row in bao_pts]
    ax2a.scatter(z_pts, dm_pts, color="#1f77b4", s=26, zorder=5, label="BOSS/eBOSS/DESI benchmark epochs")
    ax2a.scatter(z_pts, dv_pts, color="#2ca02c", s=24, marker="s", zorder=5)
    ax2a.scatter(z_pts, dh_pts, color="#ff7f0e", s=26, marker="^", zorder=5)

    ax2a.text(
        0.38,
        0.06,
        rf"$r_s(z_*) = {bao_sum['rs_star_numerical_Mpc']:.2f}\,\mathrm{{Mpc}}$"
        + "\n"
        + rf"$r_d(z_d) = {bao_sum['rd_numerical_Mpc']:.2f}\,\mathrm{{Mpc}} = {bao_sum['rd_h_inv_Mpc']:.2f}\,h^{{-1}}\,\mathrm{{Mpc}}$"
        + "\n"
        + rf"$100\theta_* = {bao_sum['100_theta_star_refg']:.4f},\;\;\ell_A = {bao_sum['l_A_refg']:.2f}$"
        + "\n"
        + rf"$(\ell_1,\ell_2,\ell_3) = ({bao_sum['l1_pred']:.1f}, {bao_sum['l2_pred']:.1f}, {bao_sum['l3_pred']:.1f})$",
        transform=ax2a.transAxes,
        fontsize=8.0,
        bbox=dict(boxstyle="round,pad=0.35", fc="#f7fbff", ec="#1f77b4", alpha=0.92),
    )

    ax2a.set_xlim(0.0, 2.5)
    ax2a.set_ylim(0.0, 44.0)
    ax2a.set_xlabel(r"Redshift $z = A^{-1} - 1$")
    ax2a.set_ylabel(r"Dimensionless BAO distance ratios")
    ax2a.set_title(rf"(a) BAO standard-ruler distances ($r_d = {bao_sum['rd_h_inv_Mpc']:.2f}\,h^{{-1}}\,\mathrm{{Mpc}}$)")
    ax2a.grid(True, ls=":", alpha=0.35)
    ax2a.legend(loc="upper left", frameon=True, framealpha=0.92)

    ax2b.plot(z_g, bao_curves["fs8_curve"], color="#1f77b4", lw=2.1, label=r"Cold phase branch $f\sigma_8(z)$ ($c_{s,C}^2 = 0$, $\gamma \simeq 6/11$)")

    rsd_z = [r["z"] for r in bao_sum["rsd_table"]]
    rsd_obs = [r["fsigma8_obs"] for r in bao_sum["rsd_table"]]
    rsd_err = [r["fsigma8_err"] for r in bao_sum["rsd_table"]]
    ax2b.errorbar(
        rsd_z,
        rsd_obs,
        yerr=rsd_err,
        fmt="o",
        color="#d62728",
        ecolor="#d62728",
        elinewidth=1.2,
        capsize=3.5,
        ms=5.2,
        label=rf"SDSS/BOSS/eBOSS RSD ($\chi^2/\mathrm{{dof}} = {bao_sum['rsd_chi2_cov_per_dof']:.2f}$)",
    )

    # Inset showing normalized growing mode D_+(A)/D_+(1) vs Jeans-suppressed alternative
    ax_in = ax2b.inset_axes([0.46, 0.11, 0.50, 0.34])
    ax_in.plot(bao_curves["A_eval"], bao_curves["D_Fiducial_norm"], color="#1f77b4", lw=1.6, label=r"$c_{s,C}^2 = 0$ (${}_2F_1$)")
    ax_in.plot(bao_curves["A_eval"], bao_curves["D_mut_cs2_1e4"], color="#d62728", ls="--", lw=1.2, label=r"$c_{s,C}^2 = 10^{-4}$ (excl.)")
    ax_in.set_xlabel(r"$A$", fontsize=7.5, labelpad=1)
    ax_in.set_ylabel(r"$D_+(A)/D_+(1)$", fontsize=7.5, labelpad=1)
    ax_in.tick_params(labelsize=7.0)
    ax_in.grid(True, ls=":", alpha=0.3)
    ax_in.legend(loc="upper left", fontsize=6.8, frameon=True)

    ax2b.set_xlim(0.0, 2.0)
    ax2b.set_ylim(0.14, 0.72)
    ax2b.set_xlabel(r"Redshift $z$")
    ax2b.set_ylabel(r"Growth rate observable $f\sigma_8(z)$")
    ax2b.set_title(r"(b) Sub-horizon linear growth & RSD $f\sigma_8(z)$")
    ax2b.grid(True, ls=":", alpha=0.35)
    ax2b.legend(loc="upper right", frameon=True, framealpha=0.92)

    fig2.tight_layout()
    fig2_path = out_dir / "fig2_sound_horizon_bao_and_growth.pdf"
    fig2.savefig(fig2_path, format="pdf", bbox_inches="tight")
    plt.close(fig2)

    # ------------------------------------------------------------------------
    # FIGURE 3: High-z JWST Chronometry (tau, t, tau_asm) & Cosmic Chronometers
    # ------------------------------------------------------------------------
    fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(11.2, 4.4))

    z_h = chrono_curves["z_high_grid"]
    ax3a.semilogy(z_h, chrono_curves["tau_b10_Myr"], color="#1f77b4", lw=2.0, label=r"Assembly clock $\tau_{\mathrm{asm}}(z;\beta_{\mathrm{asm}}=1)$ ($\mathrm{d}\tau_{\mathrm{asm}} = p\,\mathrm{d}\tau$)")
    ax3a.semilogy(z_h, chrono_curves["tau_scr_Myr"], color="#9467bd", lw=2.0, ls="-", label=r"Virial-screened $\tau_{\mathrm{asm}}(z;\beta_{\mathrm{asm}}(z))$ ($z_{\mathrm{trans}}=5$)")
    ax3a.semilogy(z_h, chrono_curves["tau_b05_Myr"], color="#2ca02c", ls="-.", lw=1.7, label=r"Constant $\tau_{\mathrm{asm}}(z;\beta_{\mathrm{asm}}=0.5)$")
    ax3a.semilogy(z_h, chrono_curves["tau_op_Myr"], color="#d62728", ls="--", lw=1.9, label=r"Operational proper age $\Delta\tau(z;\beta_{\mathrm{stel}}=0)$ ($\Lambda\mathrm{CDM}$)")
    ax3a.semilogy(z_h, chrono_curves["t_found_Myr"], color="#7f7f7f", ls=":", lw=1.5, label=r"Substrate age $\Delta t(z)$ ($\mathrm{d}t = p^{-1}\mathrm{d}\tau$)")

    ax3a.fill_between(
        z_h,
        chrono_curves["tau_op_Myr"],
        chrono_curves["tau_b10_Myr"],
        color="#1f77b4",
        alpha=0.10,
    )

    # Mark JADES-GS-z14-0 (z=14.32), JADES-GS-z13-0 (z=13.0), z=10, z=8
    jwst_marks = [
        (14.32, "JADES-GS-z14-0"),
        (13.0, "JADES-GS-z13-0"),
        (10.0, "JWST $z=10$"),
        (8.0, "Labbé+23 $z=8$"),
    ]
    for z_m, lbl in jwst_marks:
        ax3a.axvline(z_m, color="dimgray", lw=0.8, ls=":", alpha=0.65)
    ax3a.text(14.45, 75.0, "JADES-GS-z14-0\n($z=14.32$)", fontsize=7.6, color="#333333")
    ax3a.text(10.15, 130.0, "$z=10$", fontsize=7.8, color="#333333")
    ax3a.text(8.15, 180.0, "$z=8$", fontsize=7.8, color="#333333")

    ax3a.set_xlim(6.0, 18.0)
    ax3a.set_ylim(25.0, 14000.0)
    ax3a.set_xlabel(r"Redshift $z$")
    ax3a.set_ylabel(r"Accumulated age / assembly horizon [Myr]")
    ax3a.set_title(r"(a) High-$z$ chronometry: $\Delta t(z)$, $\Delta\tau(z)$, and $\tau_{\mathrm{asm}}(z;\beta_{\mathrm{asm}})$")
    ax3a.grid(True, which="both", ls=":", alpha=0.35)
    ax3a.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.3)

    # Panel (b): Low-z Cosmic Chronometer H_CC(z; beta_stel) vs Moresco+ compilation
    z_cc = chrono_curves["z_cc_grid"]
    ax3b.plot(z_cc, chrono_curves["H_cc_b0"], color="#1f77b4", lw=2.0, label=rf"$\beta_{{\mathrm{{stel}}}} = 0$ operational clock ($\chi^2/\mathrm{{dof}} = {chrono_sum['cosmic_chronometer_test']['chi2_per_dof_beta0']:.2f}$)")
    ax3b.plot(z_cc, chrono_curves["H_cc_b05"], color="#2ca02c", ls="-.", lw=1.6, label=r"Constant $\beta_{\mathrm{stel}} = 0.5$: $H_{\mathrm{CC}} = (1+z)^{-0.3} H_A(z)$")
    ax3b.plot(z_cc, chrono_curves["H_cc_b10"], color="#d62728", ls="--", lw=1.6, label=r"Constant $\beta_{\mathrm{stel}} = 1.0$: $H_{\mathrm{CC}} = (1+z)^{-0.6} H_A(z)$")

    cc_pts = chrono_curves["cc_data"]
    ax3b.errorbar(
        [p["z"] for p in cc_pts],
        [p["H"] for p in cc_pts],
        yerr=[p["err"] for p in cc_pts],
        fmt="o",
        color="black",
        ecolor="dimgray",
        elinewidth=1.0,
        capsize=2.5,
        ms=4.2,
        alpha=0.85,
        label=r"Cosmic chronometers ($0.07 \leq z \leq 1.965$)",
    )

    cc_test = chrono_sum["cosmic_chronometer_test"]
    ax3b.text(
        0.04,
        0.54,
        rf"Diagonal stellar-clock diagnostic:"
        + "\n"
        + rf"$\hat{{\beta}}_{{\mathrm{{stel}}}} = {cc_test['beta_lowz_best']:.2f} \pm {cc_test['beta_lowz_1sigma']:.2f}$"
        + "\n"
        + rf"95% CL: $[{cc_test['beta_lowz_95cl_low']:.2f}, +{cc_test['beta_lowz_95cl_high']:.2f}]$",
        transform=ax3b.transAxes,
        fontsize=8.1,
        bbox=dict(boxstyle="round,pad=0.35", fc="#f7fbff", ec="#1f77b4", alpha=0.92),
    )

    ax3b.set_xlim(0.0, 2.1)
    ax3b.set_ylim(45.0, 250.0)
    ax3b.set_xlabel(r"Redshift $z$")
    ax3b.set_ylabel(r"Chronometer rate $H_{\mathrm{CC}}(z;\beta_{\mathrm{stel}})$ [$\mathrm{km\,s^{-1}\,Mpc^{-1}}$]")
    ax3b.set_title(r"(b) Independent stellar clock: diagonal-error diagnostic")
    ax3b.grid(True, ls=":", alpha=0.35)
    ax3b.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.9)

    fig3.tight_layout()
    fig3_path = out_dir / "fig3_jwst_process_time_and_chronometers.pdf"
    fig3.savefig(fig3_path, format="pdf", bbox_inches="tight")
    plt.close(fig3)

    return {
        "fig1_scale_jacobian_and_bbn.pdf": sha256_of_file(fig1_path),
        "fig2_sound_horizon_bao_and_growth.pdf": sha256_of_file(fig2_path),
        "fig3_jwst_process_time_and_chronometers.pdf": sha256_of_file(fig3_path),
    }


# ============================================================================
# Main Execution & Verification Summary Output
# ============================================================================
def main() -> None:
    out_dir = Path(__file__).resolve().parent

    sym_res = run_symbolic_propositions()
    bg = compute_background_parameters()
    bbn_sum, bbn_curves = run_bbn_verification(bg)
    bao_sum, bao_curves = run_bao_cmb_and_lss(bg)
    chrono_sum, chrono_curves = run_chronometry_and_jwst(bg)
    mutations = run_negative_mutations(bg, bao_sum, bbn_sum)
    fig_hashes = generate_figures(
        out_dir, bg, bbn_sum, bbn_curves, bao_sum, bao_curves, chrono_sum, chrono_curves
    )

    checks = {
        "C01_prop1_gauge_dA_dlambda_zero": (
            sym_res["prop1_gauge_dA_dlambda"] == 0.0
            and sym_res["prop1_gauge_dtau_residual"] == 0.0
        ),
        "C02_prop1_log_limit_n_to_3_exact": (
            sym_res["prop1_log_limit_eps_residual"] == 0.0
            and sym_res["prop1_log_limit_Pi_residual"] == 0.0
            and sym_res["prop1_log_limit_K_minus_Pi"] == 0.0
        ),
        "C03_prop1_scale_reconstruction_A_equals_a_5_2": (
            sym_res["prop1_A_minus_a_5_2"] == 0.0
            and all(v == 0.0 for v in sym_res["prop1_inversion_residuals"])
        ),
        "C04_prop2_volume_jacobian_p3_eta_equals_A_minus_3": sym_res["prop2_jacobian_n_op_minus_A_minus_3"] == 0.0,
        "C05_prop2_cold_phase_branch_p_C_and_cs2_zero": (
            sym_res["prop2_cold_branch_p_C"] == 0.0
            and sym_res["prop2_cold_branch_cs2_C"] == 0.0
            and sym_res["prop2_affine_p_residual"] == 0.0
            and sym_res["prop2_affine_cs2"] == 0.0
        ),
        "C06_prop2_friedmann_pullback_and_matter_age_ratio": (
            sym_res["prop2_friedmann_pullback_residual"] == 0.0
            and sym_res["prop2_matter_era_tau_over_t_residual"] == 0.0
        ),
        "C07_prop3_bbn_boltzmann_clock_cancellation_exact": (
            sym_res["prop3_bbn_boltzmann_cancellation"] == 0.0
            and sym_res["prop3_bbn_boltzmann_dp_derivative"] == 0.0
            and sym_res["prop3_deuterium_burn_dp_derivative"] == 0.0
        ),
        "C08_reduced_D_clock_and_independent_constant_rate_solution": (
            bbn_sum["D_over_H_ODE_frame_invariance_rel_diff"] < 1.0e-10
            and bbn_sum["reduced_D_constant_rate_regression_relerr"] < 1.0e-9
            and abs(bbn_sum["reduced_D_rhs_regression_residual"]) < 1.0e-14
            and sym_res["prop3_reaction_volume_time_weight_residual"] == 0.0
        ),
        "C09_prop4_analytical_sound_horizon_ode_and_quadrature": (
            sym_res["prop4_sound_horizon_ode_residual"] == 0.0
            and bao_sum["rs_star_rel_diff"] < 1.0e-9
            and bao_sum["rd_rel_diff"] < 1.0e-9
        ),
        "C10_published_phase_fit_regression_and_ns_dependence": (
            np.allclose(doran_lilley_phase_shifts(.02,.3,1.),
                        [.2605306683089912,.2217293609106708,.3045023462952814],
                        rtol=0,atol=2e-14)
            and np.allclose(np.array(doran_lilley_phase_shifts(.02,.3,1.1))
                            -np.array(doran_lilley_phase_shifts(.02,.3,1.)),
                            -.0466*.2605306683089912 + np.array([0,.005,.008]),
                            rtol=0,atol=2e-14)
        ),
        "C11_prop4_growth_index_and_hypergeometric_ode": (
            abs(sym_res["prop4_growth_index_gamma0_residual"]) < 1.0e-15
            and abs(sym_res["prop4_growth_index_gamma1_residual"]) < 1.0e-15
            and bao_sum["ode_vs_hypergeom_rel_err"] < 1.0e-8
            and bao_sum["two_fluid_zero_cs2_relative_error"] < 1.0e-6
        ),
        "C12_prop4_chronometry_scaling_and_negative_mutations": (
            sym_res["prop4_tau_eff_deriv_residual"] == 0.0
            and sym_res["prop4_tau_eff_ratio_residual"] == 0.0
            and mutations["mutation1_wrong_jacobian_p2"]["rejected"]
            and mutations["mutation2_nonzero_cs2_0p10"]["rejected"]
            and mutations["mutation3_uncoupled_alpha_drift"]["rejected"]
            and mutations["mutation4_uncompensated_bbn_clock"]["rejected"]
        ),
        "C13_phase_action_c0_normalization": (
            all(x == 0.0 for x in sym_res["prop2_phase_action_variation_residuals"])
            and sym_res["prop2_phase_action_norm_residual"] == 0.0
        ),
        "C14_entropy_cooling_derivative": all(
            abs(d_ln_A_d_ln_T_bbn(T) - (math.log(A_of_T_bbn(T*math.exp(1e-5)))
                - math.log(A_of_T_bbn(T*math.exp(-1e-5))))/2e-5) < 2e-6
            for T in (.05,.2,.8,5.0)
        ),
    }

    passed = sum(1 for v in checks.values() if v)
    total = len(checks)
    status = "PASS" if passed == total else "FAIL"

    script_path = Path(__file__).resolve()
    summary_payload = {
        "manuscript_id": "IJMPD_COSMOLOGY_2026",
        "status": status,
        "status_scope": "Mathematical identities and numerical implementation regressions; PASS does not mean observational validation",
        "passed_checks": passed,
        "total_checks": total,
        "script_sha256": sha256_of_file(script_path),
        "runtime_versions": {"python": platform.python_version(), "numpy": np.__version__,
                             "scipy": scipy.__version__, "sympy": sp.__version__,
                             "matplotlib": matplotlib.__version__},
        "figure_sha256": fig_hashes,
        "checks": checks,
        "symbolic_propositions": sym_res,
        "background_parameters": bg,
        "bbn_summary": bbn_sum,
        "bao_cmb_lss_summary": bao_sum,
        "chronometry_and_jwst_summary": chrono_sum,
        "negative_mutations": mutations,
    }

    json_path = out_dir / "verification_summary.json"
    json_path.write_text(json.dumps(summary_payload, indent=2) + "\n", encoding="utf-8")

    print(f"[IJMPD_COSMOLOGY_2026] Status: {status} ({passed}/{total} PASS)")
    print(f"Delta_tau(0) = {chrono_sum['Delta_tau_0_Gyr']:.4f} Gyr, Delta_t(0) = {chrono_sum['Delta_t_0_Gyr']:.4f} Gyr, tau_eff(0; beta=1) = {chrono_sum['tau_eff_0_beta10_Gyr']:.4f} Gyr")
    print(f"BBN diagnostics (not precision abundances): Born 2Xn = {bbn_sum['Y_p_Born_bottle_tau']:.6f} / {bbn_sum['Y_p_at_PDG_tau_n']:.6f}; reduced-D = {bbn_sum['D_over_H_reduced_ODE_op']:.6e}; frame diff = {bbn_sum['D_over_H_ODE_frame_invariance_rel_diff']:.2e}")
    print(f"BAO/CMB: r_s(z_*) = {bao_sum['rs_star_numerical_Mpc']:.2f} Mpc (diff {bao_sum['rs_star_rel_diff']:.2e}), r_d = {bao_sum['rd_numerical_Mpc']:.2f} Mpc = {bao_sum['rd_h_inv_Mpc']:.2f} h^-1 Mpc")
    print(f"Low-z CC fit: beta_stel = {chrono_sum['cosmic_chronometer_test']['beta_lowz_best']:.3f} +/- {chrono_sum['cosmic_chronometer_test']['beta_lowz_1sigma']:.3f}, 95% CL [{chrono_sum['cosmic_chronometer_test']['beta_lowz_95cl_low']:.3f}, +{chrono_sum['cosmic_chronometer_test']['beta_lowz_95cl_high']:.3f}]")
    if status != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
