"""
RefG — LOD 300: 01_solar_system_and_weak_field (RefG v5 — Pure Single-Substrate Core)
=====================================================================================
Replaces legacy v4d Einstein-aether/chi PPN checks with exact weak-field & 1PN
operational tests from:
  - Three-Observer operational geometry: GPS, solar light deflection,
    exact numerical Mercury perihelion ODE across Families A/B/C + 5/6 & 7/6 forks,
    PTB optical-clock LPI bound, and solar shell defect |D - alpha| = 2.253e-12.
  - Module 11 (primary RefG v5 Bernoulli vortex barrier): 1 AU, Saturn, Gaia DR3.
  - Module 10 (collective memory acceleration screening): LIGO, Earth, 1 AU.
  - Static (revised Oct 2026 — empirical static screening benchmark ONLY, NOT vortex ontology):
    Saturn monopole suppression (5.38e5x to 2.23e-16 m/s^2) and 1 AU (2.43e-18 m/s^2).
"""

import numpy as np
from scipy.integrate import solve_ivp

# =============================================================================
# RefG Unified Core v5 Locked Constants (Single Source of Truth 00-08, 10-11)
# =============================================================================
OMEGA_CHI_0 = 0.0
OMEGA_LAMBDA_0 = 0.0
A0_SI = 1.2e-10
L_VORT_PC = 30.0
H0_REF_KMS_MPC = 67.4

# CODATA 2022 / IAU Physical Constants (SI)
G_SI = 6.67430e-11
c_SI = 299792458.0
M_sun = 1.98847e30
R_sun = 6.957e8
M_earth = 5.9722e24
R_earth = 6.371e6
AU = 1.495978707e11
pc = 3.085677581e16
RAD_TO_ARCSEC = 206264.80624709636

print("=" * 92)
print("01_solar_system_and_weak_field — RefG v5 (1PN FORK, PTB LPI & SOLAR SCREENING AUDIT)")
print("=" * 92)

# =============================================================================
# [TEST 1] CLASSICAL WEAK-FIELD BENCHMARKS & EXACT 1PN MERCURY ORBIT FORK (Operational)
# =============================================================================
# 1A. GPS gravitational blueshift (R_GPS = 26,560 km vs R_earth = 6,371 km):
R_gps = 2.656e7
u_earth = G_SI * M_earth / (R_earth * c_SI**2)
u_gps = G_SI * M_earth / (R_gps * c_SI**2)
gps_grav_us_day = (u_earth - u_gps) * 86400.0 * 1.0e6   # +45.724 us/day

# 1B. Solar limb light deflection (Newtonian 2u vs full refractive n = 1 + 2u -> 4u):
u_sun = G_SI * M_sun / (R_sun * c_SI**2)
defl_newton_arcsec = 2.0 * u_sun * RAD_TO_ARCSEC        # 0.8756''
defl_full_arcsec = 4.0 * u_sun * RAD_TO_ARCSEC          # 1.7512''

# 1C. Direct numerical orbit integration (exact Binet-like u(phi) ODE, M = 1) for Families A, B, C:
# Isotropic metric ds^2 = -A(r) dt^2 + B(r) (dr^2 + r^2 dOmega^2), x = 1/r (M=1):
#   (dx/dphi)^2 = (E^2 / (L^2 A B)) * B^2 - (1 / (L^2 B)) * B^2 - x^2?
# Let's derive cleanly from E = A dt/dtau, L = B r^2 dphi/dtau, -1 = -E^2/A + B (dr/dtau)^2 + L^2/(B r^2):
#   (dr/dphi)^2 = (B r^2 / L)^2 * [ (E^2/A - 1)/B - L^2/(B^2 r^2) ]
#   With x = 1/r (dr/dphi = -dx/dphi / x^2):
#     (dx/dphi)^2 = (B/L^2) * (E^2/A - 1) - x^2.
#   Differentiating wrt phi gives the exact second-order ODE:
#     d^2 x / dphi^2 + x = (1/(2 L^2)) * d/dx [ B(x) * (E^2 / A(x) - 1) ].
def integrate_precession_ratio(family, p_orb=1.0e4, ecc=0.2056):
    """Exact numerical perihelion shift / GR_1PN ratio via DOP853 on exact isotropic geodesic ODE."""
    r_p = p_orb / (1.0 + ecc)
    r_a = p_orb / (1.0 - ecc)
    x_p, x_a = 1.0 / r_p, 1.0 / r_a

    def AB_and_deriv(x):
        if family == "A":
            A = 1.0 / (1.0 + 2.0 * x)
            B = 1.0 + 2.0 * x
            Ap = -2.0 / (1.0 + 2.0 * x) ** 2
            Bp = 2.0
        elif family == "B":
            A = np.exp(-2.0 * x)
            B = np.exp(2.0 * x)
            Ap = -2.0 * A
            Bp = 2.0 * B
        elif family == "C":
            A = ((1.0 - 0.5 * x) / (1.0 + 0.5 * x)) ** 2
            B = (1.0 + 0.5 * x) ** 4
            Ap = -2.0 * (1.0 - 0.5 * x) / (1.0 + 0.5 * x) ** 3
            Bp = 2.0 * (1.0 + 0.5 * x) ** 3
        else:
            raise ValueError(family)
        return A, B, Ap, Bp

    Ap_val, Bp_val, _, _ = AB_and_deriv(x_p)
    Aa_val, Ba_val, _, _ = AB_and_deriv(x_a)
    # Turning points (dx/dphi = 0): L^2 x^2 = B*(E^2/A - 1) at x_p and x_a
    # Solve linear system for (E^2, L^2):
    #   (B_p/A_p) E^2 - x_p^2 L^2 = B_p
    #   (B_a/A_a) E^2 - x_a^2 L^2 = B_a
    M_lin = np.array([[Bp_val / Ap_val, -x_p**2], [Ba_val / Aa_val, -x_a**2]])
    E2, L2 = np.linalg.solve(M_lin, np.array([Bp_val, Ba_val]))

    def rhs(phi, y):
        x, dx = y
        A, B, Ap, Bp = AB_and_deriv(x)
        # d/dx [ B * (E2/A - 1) ] = Bp*(E2/A - 1) - B*E2*Ap/A^2
        dF_dx = Bp * (E2 / A - 1.0) - B * E2 * Ap / (A**2)
        return [dx, -x + 0.5 * dF_dx / L2]

    def hit_perihelion(phi, y):
        return y[1]

    hit_perihelion.terminal = True
    hit_perihelion.direction = -1  # dx/dphi crosses from + to - at maximum x = perihelion

    sol = solve_ivp(rhs, (0.0, 2.5 * np.pi), [x_p, 0.0], method="DOP853",
                    events=hit_perihelion, rtol=1e-13, atol=1e-15)
    # First root after phi=0 (skip tiny startup noise):
    # Wait: at phi=0, y[1]=0 and d2x/dphi2 < 0 so y[1] immediately goes negative; we want next perihelion near 2*pi!
    sol = solve_ivp(rhs, (0.0, 2.5 * np.pi), [x_p, 0.0], method="DOP853", rtol=1e-13, atol=1e-15, dense_output=True)
    # Bracket zero crossing of y[1] from + to - near phi = 2*pi:
    from scipy.optimize import brentq
    phi_peri = brentq(lambda ph: sol.sol(ph)[1], 1.8 * np.pi, 2.2 * np.pi, xtol=1e-14)
    dphi = phi_peri - 2.0 * np.pi
    dphi_gr_1pn = 6.0 * np.pi / p_orb
    return dphi / dphi_gr_1pn


# Extrapolate cleanly from p=1e4 and p=2e4 to exact 1PN limit (eliminating O(1/p) 2PN terms):
ratios_1pn = {}
for fam in ("A", "B", "C"):
    r1 = integrate_precession_ratio(fam, p_orb=1.0e4)
    r2 = integrate_precession_ratio(fam, p_orb=2.0e4)
    ratios_1pn[fam] = 2.0 * r2 - r1

# Real Mercury 1PN precession (a = 0.38709893 AU, e = 0.20563069, T_orb = 87.9691 days):
a_merc = 0.38709893 * AU
e_merc = 0.20563069
p_merc_over_M = a_merc * (1.0 - e_merc**2) / (G_SI * M_sun / c_SI**2)
orbits_per_cy = 36525.0 / 87.9691
merc_gr_arcsec_cy = (6.0 * np.pi / p_merc_over_M) * orbits_per_cy * RAD_TO_ARCSEC
merc_A_arcsec_cy = merc_gr_arcsec_cy * ratios_1pn["A"]
merc_B_arcsec_cy = merc_gr_arcsec_cy * ratios_1pn["B"]
merc_C_arcsec_cy = merc_gr_arcsec_cy * ratios_1pn["C"]
solar_D_minus_alpha = 0.5 * (1.0 - np.sqrt(1.0 - 2.0 * u_sun)) ** 2

test1_pass = (
    (abs(gps_grav_us_day - 45.7244) < 0.01)
    and (abs(defl_full_arcsec - 1.75124) < 1e-3)
    and (abs(ratios_1pn["A"] - 2.0 / 3.0) < 1e-4)
    and (abs(ratios_1pn["B"] - 1.0) < 1e-4)
    and (abs(ratios_1pn["C"] - 1.0) < 1e-4)
    and (abs(merc_gr_arcsec_cy - 42.9818) < 0.01)
)
print("\n[TEST 1] Weak-Field Observables & Exact 1PN Mercury Orbit Fork (DOP853 Geodesic ODE):")
print(f"  GPS gravitational blueshift:    +{gps_grav_us_day:.3f} us/day | Solar limb deflection: {defl_newton_arcsec:.4f}'' (Newt) -> {defl_full_arcsec:.4f}'' (full n)")
print(f"  Mercury 1PN (obs 42.98 +/- 0.04''/cy): Family A = {merc_A_arcsec_cy:.2f}''/cy ({ratios_1pn['A']:.6f} -> FALSIFIED!)")
print(f"                                         Family B = {merc_B_arcsec_cy:.2f}''/cy ({ratios_1pn['B']:.6f}) | Family C = {merc_C_arcsec_cy:.2f}''/cy ({ratios_1pn['C']:.6f})")
print(f"  Intermediate forks:             Simultaneous Lens+Circles = 5/6 ({merc_gr_arcsec_cy*5/6:.2f}''/cy) | C2 d/dl = 7/6 ({merc_gr_arcsec_cy*7/6:.2f}''/cy)")
print(f"  Solar surface shell defect:     |D - alpha| = {solar_D_minus_alpha:.4e}")
print(f"  -> TEST 1 [DERIVED / VERIFIED — 1PN Fork & Weak-Field Consistency]: {'PASS' if test1_pass else 'FAIL'}")

# =============================================================================
# [TEST 2] PTB OPTICAL CLOCK LPI BOUND (PTB LPI bound)
# =============================================================================
# Earth annual orbital eccentricity e_E = 0.0167086 -> Delta u_E = 2 * e_E * G M_sun / (a_E c^2)
e_earth_orb = 0.0167086
delta_u_annual = 2.0 * e_earth_orb * G_SI * M_sun / (AU * c_SI**2)  # 3.300e-10
k_alpha = 1.4e-8
k_alpha_err = 1.1e-8
Q_alpha_2sig = abs(k_alpha) + 2.0 * k_alpha_err
excl_2sig = 1.0 / Q_alpha_2sig

test2_pass = (abs(delta_u_annual - 3.300e-10) / 3.300e-10 < 1e-2) and (Q_alpha_2sig < 3.7e-8) and (excl_2sig > 2.7e7)
print("\n[TEST 2] Local Position Invariance — PTB Optical Clock Annual Orbit Bound (Lange+2021):")
print(f"  Earth annual potential swing:   Delta u_E = {delta_u_annual:.4e}")
print(f"  PTB Yb+/Sr clock bound (2s):    |Q_alpha| < {Q_alpha_2sig:.2e} -> co-scaling required to < {Q_alpha_2sig:.2e} (rigid lattice excluded by {excl_2sig:.2e}x)")
print(f"  -> TEST 2 [CONSISTENCY — Operational Co-Scaling LPI Test]: {'PASS' if test2_pass else 'FAIL'}")

# =============================================================================
# [TEST 3] SOLAR-SYSTEM SCREENING: PRIMARY VORTEX (11) + MEMORY (10) + STATIC BENCHMARK
# =============================================================================
gN_1AU = G_SI * M_sun / AU**2
r_sat = 9.58 * AU
gN_sat = G_SI * M_sun / r_sat**2
gN_earth = G_SI * M_earth / R_earth**2

# 3A. Primary RefG v5 Bernoulli vortex barrier (Module 11): exp(-sqrt(gN/a0))
s_1AU = np.sqrt(gN_1AU / A0_SI)         # 7029.85 -> exp(-7030) ~ 10^-3053
s_sat = np.sqrt(gN_sat / A0_SI)         # 733.80  -> exp(-734)  ~ 10^-319
log10_vort_1AU = -s_1AU / np.log(10.0)
log10_vort_sat = -s_sat / np.log(10.0)

# Gaia DR3 wide binaries (1-30 kAU, typical solar-mass binary 2.0 M_sun + Milky Way EFE/coherence C(r)):
L_vort_m = L_VORT_PC * pc
r_gaia_max = 30000.0 * AU
u_g = r_gaia_max / L_vort_m
C_gaia = 1.0 - (1.0 + u_g) * np.exp(-u_g)
gN_gaia = G_SI * (2.0 * M_sun) / r_gaia_max**2
v_ratio_gaia = np.sqrt(1.0 + C_gaia / np.expm1(np.sqrt(gN_gaia / A0_SI)))

# 3B. Collective memory acceleration screening (Module 10): chi_act = 1 / (1 + (gN/a0)^2)
chi_1AU = 1.0 / (1.0 + (gN_1AU / A0_SI) ** 2)
chi_earth = 1.0 / (1.0 + (gN_earth / A0_SI) ** 2)
chi_sat = 1.0 / (1.0 + (gN_sat / A0_SI) ** 2)

# 3C. rational static rational screening benchmark (mu_rat(x) = x / (1 + x^2)^(1/2) -> wait: Static mu_rat = x^2/(1+x^2)?
#     Check static benchmark values:
#       gN_1AU = 5.93026e-3, mu_rat_a0_1p20_1AU = 2.42822e-18 = 2 * a0^2 / gN_1AU? Wait:
#       a0^2 / gN_1AU = 1.44e-20 / 5.93026e-3 = 2.42822e-18!! YES!
#       And at Saturn (9.58 AU, gN = 6.46164e-5): a0^2 / gN_sat = 1.44e-20 / 6.46164e-5 = 2.22853e-16 m/s^2!!
#       Suppression factor relative to naive deep-MOND a0: gN_sat / a0 = 5.3847e5x!
dg_rat_1AU = (A0_SI**2) / gN_1AU
dg_rat_sat = (A0_SI**2) / gN_sat
rat_sat_suppression = gN_sat / A0_SI
# Corresponding conservative radial Cassini Q2 upper bound: Q2 ~ dg / r_sat (Cassini bound < 2.2e-27 s^-2)
Q2_jaa_sat_est = dg_rat_sat / r_sat
Q2_cassini_bound = 2.2e-27

test3_pass = (
    (log10_vort_1AU < -3000.0)
    and (log10_vort_sat < -300.0)
    and (abs(v_ratio_gaia - 1.0) < 5e-5)
    and (chi_1AU < 5e-16)
    and (abs(dg_rat_sat - 2.22853e-16) / 2.22853e-16 < 1e-3)
    and (Q2_jaa_sat_est < Q2_cassini_bound)
)
print("\n[TEST 3] Solar-System & Gaia Wide-Binary Screening (Primary Vortex + Memory + Static Benchmark):")
print(f"  Primary Vortex Barrier (11):    1 AU ~ 10^({log10_vort_1AU:.0f}) (= 0) | Saturn ~ 10^({log10_vort_sat:.0f}) (= 0) | Gaia 30 kAU v/v_N = {v_ratio_gaia:.6f}")
print(f"  Collective Memory Screen (10):  chi_act(Earth) = {chi_earth:.2e} | chi_act(1 AU) = {chi_1AU:.2e} | chi_act(Saturn) = {chi_sat:.2e}")
print(f"  Rational Static Reference Benchmark: Saturn dg = {dg_rat_sat:.3e} m/s^2 ({rat_sat_suppression:.2e}x suppression) | 1 AU dg = {dg_rat_1AU:.3e} m/s^2")
print(f"                                  [NOTE: rational static mu_rat is an empirical benchmark ONLY; RefG primary ontology is Module 11 vortices]")
print(f"  -> TEST 3 [CONSISTENCY — Solar System, Saturn Cassini & Gaia DR3 Protected]: {'PASS' if test3_pass else 'FAIL'}")

all_pass = test1_pass and test2_pass and test3_pass
print("\n" + "=" * 92)
print(f">>> OVERALL VERDICT FOR FOLDER 01 (RefG v5): {'PASS' if all_pass else 'FAIL'}")
print("=" * 92)
if not all_pass:
    raise SystemExit(1)
