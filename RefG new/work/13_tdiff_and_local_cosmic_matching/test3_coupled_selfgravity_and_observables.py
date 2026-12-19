"""Module 13. Local and cosmological diagnostics for RefG v6.

The modulus source follows from the action. The Newtonian estimates assume
small excitation, weak fields and a quasistatic modulus. The equilibrium
envelope has zero flux. Its outer radius and Mars bounds require spherical
hydrostatics and do not constrain a general accreting solution.

Compare 8.5 eV and 200 eV, then solve for the scale at which each Mars
precession model reaches one tabulated uncertainty. The solar mass budget
assumes a prescribed throughput. Cassini uses a separate spherical proxy.
Capture, stripping, full orbital fits and two-way Doppler fits remain open.
"""

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

if not __debug__:
    raise RuntimeError("Run this script without -O to enable the checks.")

# ==============================================================================
# PHYSICAL CONSTANTS (CODATA / IAU / NASA-JPL)
# ==============================================================================
c_SI = 2.99792458e8            # m/s
G_SI = 6.67430e-11             # m^3 / (kg s^2)
hbar_SI = 1.054571817e-34      # J s
eV_J = 1.602176634e-19         # J / eV
M_sun = 1.98847e30             # kg
R_sun = 6.957e8                # m
AU_m = 1.495978707e11          # m
kpc_m = 3.08567758149e19       # m
pc_m = 1e-3 * kpc_m
yr_s = 365.25 * 86400.0
arcsec_rad = np.pi / (180.0 * 3600.0)

eV4_to_kgm3 = (eV_J**4) / (hbar_SI**3 * c_SI**5)
H0_SI = 67.4e3 / (1e3 * kpc_m)  # s^-1
rho_sub_MW = 0.3e9 * eV_J / (c_SI**2 * 1e-6)  # Fiducial local substrate, kg/m^3

M_8p5 = 8.5
M_200 = 200.0
scales_eV = (M_8p5, M_200)
alpha_q = -0.05
rg_sun = G_SI * M_sun / c_SI**2


def rho_star(scale_eV):
    return scale_eV**4 * eV4_to_kgm3


def k_eff(scale_eV):
    return np.sqrt(8*np.pi*G_SI*(1 + 2*alpha_q**2)*rho_star(scale_eV)/c_SI**2)


def banner(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def integrate_relative(integrand, upper, rtol=1e-11):
    """Integrate from zero with a relative tolerance even for tiny signals."""
    value, estimate = quad(integrand, 0.0, upper, epsabs=0.0, epsrel=rtol)
    assert np.isfinite(value) and estimate <= rtol * abs(value)
    return value


# ==============================================================================
# PART 1: EXACT RefG v6 MODULUS EQUATION & QUASI-STATIC SIGN PROOF (M13-5)
# ==============================================================================
banner("PART 1. MODULUS EQUATION AND SIGN (v6/manuscript.tex, lines 99-104)")

X_s, X00, P2, aq, Mpl, phi_s, mq, eps_s = sp.symbols(
    "X X00 P2 aq Mpl phi mq eps", real=True
)
X0_phi = X00 * sp.exp(2 * aq * phi_s / Mpl)
rhs_Box_phi = sp.simplify(-sp.diff(sp.Rational(1, 2) * P2 * (X_s - X0_phi)**2, phi_s))
M4_sym = sp.Symbol("M4", positive=True)
rhs_in_eps = sp.simplify(rhs_Box_phi.subs(X_s, X0_phi * (1 + eps_s)).subs(P2, M4_sym / (2 * X0_phi**2)))
rho_sub_sym = M4_sym * eps_s * (1 + sp.Rational(3, 4) * eps_s)
P_sub_sym = M4_sym * eps_s**2 / 4
trace_T = sp.simplify(rho_sub_sym - 3 * P_sub_sym)

assert sp.simplify(trace_T - M4_sym * eps_s) == 0
assert sp.simplify(rhs_in_eps - (aq / Mpl) * trace_T) == 0
print("  [PASS] rho_sub - 3 P_sub = M^4 eps.")
print(f"  [PASS] Box(phi) - m_q^2 phi = {rhs_in_eps} in signature (-+++).")
print("         In FLRW, Box(phi) = -phi_ddot - 3 H phi_dot (manuscript.tex, line 169).")

# For matching boundary data, negligible pressure and scales well below the
# modulus Compton wavelength, delta(phi)/M_Pl = 2 alpha_q Phi_sub / c^2.
# Potential variables here are dimensionless. Only the substrate term is enhanced.
Phi_N_sym = sp.Symbol("Phi_N", negative=True)
dphi_over_Mpl_sym = +2 * aq * Phi_N_sym
V_eff_sub = sp.simplify(Phi_N_sym + aq * dphi_over_Mpl_sym)
assert sp.simplify(V_eff_sub - (1 + 2 * aq**2) * Phi_N_sym) == 0
# v_c^2 measures r*dPhi_total/dr. A potential needs a profile and a reference.
Phi_MW_proxy = -((220e3 / c_SI)**2)
dphi_MW_proxy = 2.0 * alpha_q * Phi_MW_proxy
print(f"  [PASS] Substrate self-gravity factor 1 + 2 alpha_q^2 = {1 + 2*alpha_q**2:.4f}.")
print(f"  [ESTIMATE] Assuming Phi_sub/c^2 ~ -(220 km/s / c)^2 gives delta(phi)/M_Pl ~ {dphi_MW_proxy:+.3e}.")


# ==============================================================================
# PART 2. CONSTANT-MODULUS SHIFT AND BACKGROUND TIMESCALE
# ==============================================================================
banner("PART 2. FREE FALL FROM REST IN FIXED NEWTONIAN POTENTIALS")

# Assume negligible pressure forces and static mass distributions.
# Let D_i = Phi_i(start) - Phi_i(end) >= 0, i = bar, sub.
# v0^2/2 = D_bar + D_sub. Including the extra attraction adds 2 alpha_q^2 D_sub.
# The fractional speed shift therefore uses f_drop = D_sub / (D_bar + D_sub).
def free_fall_shift_pct(f_drop):
    assert 0.0 <= f_drop <= 1.0
    # Preserve the signal as f_drop approaches zero.
    return 100.0 * np.expm1(0.5 * np.log1p(2.0 * alpha_q**2 * f_drop))


shift_Rh_pct = (1.0 / np.sqrt(1.0 + 2.0 * alpha_q**2) - 1.0) * 100.0
assert free_fall_shift_pct(0.0) == 0
assert np.isclose(free_fall_shift_pct(1.0), 0.24968828, rtol=1e-7, atol=0.0)

# Uniform spherical substrate through 2 AU, plus a central point mass.
# The interior field is g_sub = (4 pi G rho / 3) r. Exterior shells
# contribute equal potential offsets at both endpoints.
r_start_ff, r_end_ff = 2.0 * AU_m, AU_m
field_coeff = (4.0 * np.pi / 3.0) * G_SI * rho_sub_MW
force_ratio = field_coeff * r_end_ff**3 / (G_SI * M_sun)  # g_sub/g_sun
drop_sub = field_coeff * (r_start_ff**2 - r_end_ff**2) / 2.0
drop_sun = G_SI * M_sun * (1.0 / r_end_ff - 1.0 / r_start_ff)
f_drop = drop_sub / (drop_sun + drop_sub)
shift_vff_pct = free_fall_shift_pct(f_drop)
assert np.isclose(drop_sub / drop_sun, 3.0 * force_ratio, rtol=1e-14, atol=0.0)
assert np.isclose(shift_vff_pct, 2.828767855e-18, rtol=1e-8, atol=0.0)
print(f"  [PASS] Pure substrate limit. Polytrope radius shift {shift_Rh_pct:+.3f}%, speed shift {free_fall_shift_pct(1.0):+.3f}%.")
print(f"  [ESTIMATE] Uniform substrate. Local force ratio g_sub/g_sun at 1 AU ~ {force_ratio:.3e}.")
print(f"             From 2 AU to 1 AU, f_drop ~ {f_drop:.3e}, speed shift ~ {shift_vff_pct:+.3e}%.")

print("  [INFO] Background indicator |Delta eps/eps|_bg ~ 3(1 + alpha_q x') H_0 t_dyn.")
print("         The local nonlinear error remains open.")
for label, t_dyn_s in [
    ("Solar System (1 AU, 1 yr)", yr_s),
    ("Sgr A* capture (3.7 pc / 100 km/s)", (3.70 * pc_m) / 100e3),
    ("Milky Way disk (10 kpc / 220 km/s)", (10.0 * kpc_m) / 220e3),
]:
    drift = 3.0 * (1.0 + 0.0228) * H0_SI * t_dyn_s
    print(f"         {label:35s}: ~ {drift:.2e}")


# ==============================================================================
# PART 3. STATIC EQUILIBRIUM, TRANSONIC LIMIT AND STATIC SELF-GRAVITY
# ==============================================================================
banner("PART 3. STATIC EQUILIBRIUM, TRANSONIC LIMIT AND STATIC SELF-GRAVITY")

# Fixed modulus on Schwarzschild. For eps_inf -> 0+, the static and critical
# solutions share the leading 2/y exterior term, with relative difference 2/(y-2).
y_s = sp.Symbol("y", positive=True)
eps_stat_y = 2 / (y_s - 2)
eps_acc_y = 2 / y_s
f_y = 1 - 2 / y_s
ur_acc = 2 / sp.sqrt(y_s * (y_s + 2))
assert sp.simplify((1 + eps_stat_y) * f_y - 1) == 0
assert sp.simplify((1 + eps_acc_y) * (f_y + ur_acc**2) - 1) == 0
assert sp.simplify(y_s**2 * eps_acc_y * sp.sqrt(1 + eps_acc_y) * ur_acc - 4) == 0
assert eps_stat_y.subs(y_s, 6) == sp.Rational(1, 2)
assert sp.limit(eps_stat_y, y_s, 2, dir="+") == sp.oo
assert eps_acc_y.subs(y_s, 6) == sp.Rational(1, 3)
assert eps_acc_y.subs(y_s, 2) == 1
print("  [PASS] Fixed-modulus Schwarzschild solutions as eps_inf -> 0+.")
print("         Static (Phi = 0), eps = 2/(y-2) -> 0.5000 at 6 r_g, +oo at horizon y = 2.")
print("         Transonic (Phi -> 4), eps = 2/y -> 0.3333 at 6 r_g, 1.0000 at horizon y = 2.")
print("         Static Newtonian self-gravity is treated below. Coupled transonic accretion remains OPEN.")

# 3B) Exact coupled static Newtonian self-gravitating hydrostatic ODE around central mass M:
#       (1/r^2) d/dr (r^2 d(eps)/dr) + k_eff^2 * eps = -(8 pi G M / c^2) delta^(3)(r),
#       k_eff = sqrt(8 pi G (1 + 2 alpha_q^2) M^4 / c^2) = pi / R_{h,eff}.
#     General spherical solution for r > 0:
#       eps(r) = (2 r_g / r) cos(k_eff r) + C_2 sin(k_eff r) / (k_eff r).
k_eff_200 = k_eff(M_200)
R_h_eff_200 = np.pi / k_eff_200
R_zero_C0 = 0.5 * R_h_eff_200

r_s, k_eff_s, rg_s, R_out_s = sp.symbols("r k_eff rg R", positive=True)
C2_s = sp.Symbol("C2", real=True)
eps_exact_sg = (2 * rg_s / r_s) * sp.cos(k_eff_s * r_s) + C2_s * sp.sin(k_eff_s * r_s) / (k_eff_s * r_s)
assert sp.simplify(sp.diff(r_s**2 * sp.diff(eps_exact_sg, r_s), r_s) / r_s**2 + k_eff_s**2 * eps_exact_sg) == 0
assert sp.limit(r_s * eps_exact_sg, r_s, 0, dir="+") == 2 * rg_s
assert sp.simplify(eps_exact_sg.subs(r_s, sp.pi/k_eff_s) + 2*rg_s*k_eff_s/sp.pi) == 0

# Independent SciPy ODE check (for C_2 = 0 on Sgr A*):
rg_sgra = G_SI * (4.3e6 * M_sun) / c_SI**2
r_start = 1e-4 * pc_m
eps_start = (2.0 * rg_sgra / r_start) * np.cos(k_eff_200 * r_start)
deps_start = -(2.0 * rg_sgra / r_start**2) * np.cos(k_eff_200 * r_start) - (2.0 * rg_sgra * k_eff_200 / r_start) * np.sin(k_eff_200 * r_start)
sol_sg = solve_ivp(
    lambda rr, yy: [yy[1], -(2.0 / rr) * yy[1] - (k_eff_200**2) * yy[0]],
    [r_start, 0.7 * pc_m],
    [eps_start, deps_start],
    rtol=1e-11, atol=1e-15, dense_output=True
)
assert sol_sg.success
r_chk = 0.3 * pc_m
eps_ana_chk = (2.0 * rg_sgra / r_chk) * np.cos(k_eff_200 * r_chk)
assert abs(sol_sg.sol(r_chk)[0] - eps_ana_chk) / abs(eps_ana_chk) < 1e-9
assert abs(sol_sg.sol(R_zero_C0)[0]) / eps_ana_chk < 1e-9

# Sensitivity to the homogeneous mode in the static solar solution.
for scale in scales_eV:
    k = k_eff(scale)
    R_sg = c_SI / np.sqrt(4*np.pi*G_SI*rho_star(scale))
    local_ratio = rho_sub_MW / rho_star(scale)
    eps_MW = 2*local_ratio / (1 + np.sqrt(1 + 3*local_ratio))
    print(f"\n  [PASS] {scale:g} eV. R_sg = {R_sg/pc_m:.5g} pc. First zero below pi/k = {np.pi/k/pc_m:.6f} pc.")
    print("         Relative deviations from 2 r_g / r for illustrative C_2 choices.")
    for pname, a_AU in [("Earth", 1.00000011), ("Mars", 1.52366231), ("Saturn", 9.53707032)]:
        rr_p = a_AU * AU_m
        eps_tf = 2.0 * rg_sun / rr_p
        rel_c0 = 2.0 * np.sin(0.5 * k * rr_p)**2
        rel_cmw = abs(eps_MW * np.sinc(k*rr_p / np.pi) / eps_tf - rel_c0)
        print(f"           {pname:6s} ({a_AU:6.3f} AU): C_2=0 {rel_c0:.3e} | C_2=eps_MW {rel_cmw:.3e}")

# For a nonnegative solution at 0 < R < pi/k, eps(R) >= 0 requires
# C2 >= -2 r_g k cot(kR). On (0,R] the coefficient of C2 is positive.
# The minimum is attained at equality, with eps_min(r) >= 0 throughout.
C2_min_expr = -2 * rg_s * k_eff_s * sp.cos(k_eff_s * R_out_s) / sp.sin(k_eff_s * R_out_s)
eps_min_expr = sp.trigsimp(eps_exact_sg.subs(C2_s, C2_min_expr))
eps_min_target = (2 * rg_s / r_s) * sp.sin(k_eff_s * (R_out_s - r_s)) / sp.sin(k_eff_s * R_out_s)
assert sp.simplify(sp.trigsimp(eps_min_expr - eps_min_target)) == 0
assert sp.simplify(eps_min_expr.subs(r_s, R_out_s)) == 0
assert sp.simplify(eps_exact_sg - eps_min_expr
                   - (C2_s - C2_min_expr) * sp.sin(k_eff_s*r_s)/(k_eff_s*r_s)) == 0
print("  [PASS] For static profiles nonnegative through R < pi/k,")
print("         eps(r) / (2 r_g / r) >= sin[k (R - r)] / sin(k R) for 0 < r <= R.")


# ==============================================================================
# PART 4. FIRST-ORDER ORBITAL PERTURBATIONS AND CONDITIONAL CASSINI ESTIMATE
# ==============================================================================
banner("PART 4. PLANETARY PRECESSION AND THE CASSINI PROXY")

# Pitjev & Pitjeva (2013), arXiv:1306.5534 Table 7. The density limits come
# from the perihelion uncertainties. Both comparisons use the same evidence.
# Name, semimajor axis (AU), eccentricity, period (yr), uncertainty (arcsec/yr), density limit (kg/m^3).
planets = [
    ("Earth",  1.00000011, 0.01671022, 1.0000174, 1.9e-6, 1.4e-16),
    ("Mars",   1.52366231, 0.09341233, 1.8808476, 3.7e-7, 1.4e-17),
    ("Saturn", 9.53707032, 0.05415060, 29.447498, 4.7e-6, 1.1e-17),
]

# Symbolic Gauss precession for rho = A / r:
E_s, e_s, n_s, a_s, a_c = sp.symbols("E e n a a_c", positive=True)
avg_cos_f = sp.integrate((sp.cos(E_s) - e_s), (E_s, 0, 2 * sp.pi)) / (2 * sp.pi)
dvarpi_dt_exact = sp.simplify((a_c * sp.sqrt(1 - e_s**2) / (n_s * a_s * e_s)) * avg_cos_f)
assert sp.simplify(dvarpi_dt_exact + a_c * sp.sqrt(1 - e_s**2) / (n_s * a_s)) == 0

print("  4A) Reference test-fluid profile rho = A/r. Self-gravity is omitted.")
print("      With self-gravity the C_2 = 0 solution includes a cos(kr) factor.")
for scale in scales_eV:
    A_hyd = 2*rg_sun*rho_star(scale)
    for name, a_AU, ecc, T_yr, sig_pi, rho_lim in planets:
        a_m = a_AU * AU_m
        n_rad_s = 2.0 * np.pi / (T_yr * yr_s)
        rho_hyd = A_hyd / a_m
        ratio_rho = rho_hyd / rho_lim
        dvarpi_rad_s = -2*np.pi*G_SI*A_hyd*np.sqrt(1.0 - ecc**2) / (n_rad_s * a_m)
        dvarpi_arcsec_yr = dvarpi_rad_s * yr_s / arcsec_rad
        ratio_pi = abs(dvarpi_arcsec_yr) / sig_pi
        assert dvarpi_arcsec_yr < 0
        if name == "Earth":
            np.testing.assert_allclose([ratio_rho, ratio_pi],
                                       np.array([52.346714, 52.874900])*(scale/200)**4, rtol=1e-7)
        print(f"    {scale:g} eV {name:6s} (a={a_AU:6.3f} AU): rho = {rho_hyd:.3e} kg/m^3 ({ratio_rho:.6g}x Table 7) | "
              f"Delta(varpi_dot) = {dvarpi_arcsec_yr:+.3e} arcsec/yr ({ratio_pi:.7g}x uncertainty)")

# 4B. Mars. Apply Gauss' equation to a Kepler ellipse (0 < e < 1).
# For r = a(1-e^2)/(1+e cos f) and radial perturbation -G M(<r)/r^2,
# <varpi_dot> = G/(2 pi n a^3 e) integral M(<r) cos(f) df.
# Integrate by parts, using periodicity, M'(r) = 4 pi r^2 rho(r) and
# dr/df = e sin(f) r^2/[a(1-e^2)]. This gives
# <varpi_dot> = -2 G/[n a^4(1-e^2)] integral rho(r) r^4 sin^2(f) df.
# The weight of rho in the absolute rate is nonnegative. Thus the same
# extremal density minimizes the absolute precession for every admissible
# C_2 if the envelope covers the orbit. Mass inside perihelion cancels.
f_s = sp.Symbol("f", real=True)
r_kepler = a_s * (1 - e_s**2) / (1 + e_s * sp.cos(f_s))
assert sp.simplify(sp.diff(r_kepler, f_s) - e_s * sp.sin(f_s) * r_kepler**2 / (a_s * (1 - e_s**2))) == 0

# By concavity of sin on [0, kR] for kR < pi, rho_min >= A/r - A/R.
# The uniform term contributes the opposite of a/R times the A/r rate.
# For uniform density, M(<r) ~ r^3 and the radial force scales as r.
uniform_average = sp.integrate(
    (sp.cos(E_s) - e_s) * (1 - e_s*sp.cos(E_s)), (E_s, 0, 2*sp.pi)
) / (2*sp.pi)
assert sp.simplify(uniform_average + 3*e_s/2) == 0

u_s = sp.Symbol("u", positive=True)
mass_integrand = 4 * sp.pi * u_s**2 * M4_sym * eps_min_target.subs(r_s, u_s)
M_enc_min_sym = sp.simplify(sp.integrate(mass_integrand, (u_s, 0, r_s)))
assert sp.simplify(sp.diff(M_enc_min_sym, r_s) - mass_integrand.subs(u_s, r_s)) == 0
assert sp.simplify(M_enc_min_sym.subs(r_s, 0)) == 0

_, a_AU, e_mars, T_yr, sig_mars, rho_lim_mars = planets[1]
a_mars = a_AU * AU_m
n_mars = 2.0 * np.pi / (T_yr * yr_s)
R_sat = planets[2][1] * AU_m
R_aphelion = a_mars * (1 + e_mars)


def profile_ratio(r, k, R):
    """Density divided by A/r. R=None denotes the reference profile."""
    if R is None:
        return 1.0
    assert 0 < k*R < np.pi
    return np.sin(k*(R-r)) / np.sin(k*R)


def envelope_mass(r, R, scale_eV):
    """Point-source model integrated to r <= R, with first zero at R."""
    assert 0.0 < r <= R
    k = k_eff(scale_eV)
    # Integrate on [0,1] to avoid cancellation in the closed form for small kR.
    return 8*np.pi*rg_sun*rho_star(scale_eV)*r**2 * integrate_relative(
        lambda x: x * profile_ratio(r*x, k, R), 1.0, rtol=1e-13
    )


def mars_rate(scale_eV, R):
    """Signed precession in rad/s from the density along the Mars orbit."""
    assert R is None or R_aphelion <= R
    k = k_eff(scale_eV)
    A = 2*rg_sun*rho_star(scale_eV)

    def density_kernel(f):
        x = (1 - e_mars**2) / (1 + e_mars*np.cos(f))
        return x**3 * profile_ratio(a_mars*x, k, R) * np.sin(f)**2

    weight = -2*G_SI*A / (n_mars*a_mars*(1-e_mars**2))
    return weight * integrate_relative(density_kernel, 2*np.pi)


def check_mars_bound(scale_eV, R, label, expected):
    """First-order minimum for a static nonnegative envelope through R."""
    a, e, n, k = a_mars, e_mars, n_mars, k_eff(scale_eV)
    assert R_aphelion <= R < np.pi/k
    A = 2*rg_sun*rho_star(scale_eV)
    C2_min = -2.0 * rg_sun * k / np.tan(k * R)

    # Evaluate the symbolic mass at 50-digit working precision using the
    # same input constants. This checks numerical cancellation in the integral.
    mass_mp = float(M_enc_min_sym.evalf(50, subs={
        r_s: sp.Float(a, 50), R_out_s: sp.Float(R, 50), k_eff_s: sp.Float(k, 50),
        rg_s: sp.Float(rg_sun, 50), M4_sym: sp.Float(rho_star(scale_eV), 50)
    }))
    assert np.isclose(envelope_mass(a, R, scale_eV), mass_mp, rtol=1e-12, atol=0.0)

    # Two anomaly variables for the same enclosed-mass calculation.
    def gauss_E(E):
        r = a * (1 - e*np.cos(E))
        return G_SI * envelope_mass(r, R, scale_eV) / r**2 * (np.cos(E) - e)

    def gauss_f(f):
        r = a * (1 - e**2) / (1 + e*np.cos(f))
        return envelope_mass(r, R, scale_eV) * np.cos(f)

    full = 2.0 * np.pi
    rate_E = np.sqrt(1-e**2) / (full*n*a*e) * integrate_relative(gauss_E, full)
    rate_f = G_SI / (full*n*a**3*e) * integrate_relative(gauss_f, full)
    rate_kernel = mars_rate(scale_eV, R)
    assert rate_kernel < 0
    assert np.allclose([rate_E, rate_f], rate_kernel, rtol=1e-10, atol=0.0)
    chord_bound = 2*np.pi*G_SI*A * np.sqrt(1-e**2) / (n*a) * (1-a/R)
    # At 8.5 eV the difference can fall below floating-point resolution.
    assert abs(rate_kernel) >= chord_bound*(1-2e-14) > 0
    density_ratio = A * profile_ratio(a, k, R) / (a * rho_lim_mars)
    rate_arcsec = rate_kernel * yr_s / arcsec_rad
    rate_ratio = abs(rate_arcsec) / sig_mars
    np.testing.assert_allclose([density_ratio, rate_ratio], expected, rtol=1e-11, atol=0)
    print(f"      {scale_eV:g} eV, {label} ({R/AU_m:.6f} AU), C_2,min ~ {C2_min:.6e}")
    print(f"        Density at a_Mars ~ {density_ratio:.9g} times the tabulated density limit.")
    print(f"        Rate ~ {rate_arcsec:+.8e} arcsec/yr, magnitude ~ {rate_ratio:.9g} times the reported uncertainty.")
    print(f"        Analytic chord bound ~ {chord_bound * yr_s / arcsec_rad / sig_mars:.9g} times that uncertainty.")


print("\n  4B) Minimum Mars density and first-order precession magnitude.")
print("      Assumption for each row — the static envelope stays nonnegative to the stated radius.")
check_mars_bound(M_8p5, R_sat, "Saturn semimajor axis", (9.41800107849e-4, 9.14901486630e-4))
check_mars_bound(M_8p5, R_aphelion, "Mars aphelion", (9.57583607221e-5, 9.30234195682e-5))
check_mars_bound(M_200, R_sat, "Saturn semimajor axis", (288.67090645087, 280.42621704690))
check_mars_bound(M_200, R_aphelion, "Mars aphelion", (29.35087025611, 28.51258415387))
print("      [PASS] Two orbital parametrizations agree with the density integral and satisfy the chord bound.")


# The A/r reference and chord scale as M^4. For the sine profile the ratio
# sin[k(R-r)]/sin(kR) also increases with k on (0,pi/R) since x*cot(x)
# decreases on (0,pi). Thus each fixed-R crossing is unique in this domain.
def mars_residual(scale_eV, R):
    return -mars_rate(scale_eV, R)*yr_s/(arcsec_rad*sig_mars) - 1.0


for scale in scales_eV:
    reference_rate = -4*np.pi*G_SI*rg_sun*rho_star(scale)*np.sqrt(1-e_mars**2)/(n_mars*a_mars)
    assert np.isclose(mars_rate(scale, None), reference_rate, rtol=1e-12, atol=0)

print("      Conditional crossings of one tabulated precession uncertainty.")
for label, radius, expected_root in [
    ("A/r reference", None, 46.79246349),
    ("Saturn semimajor axis", R_sat, 48.87371392),
    ("Mars aphelion", R_aphelion, 86.55075300),
]:
    root = brentq(mars_residual, M_8p5, M_200, args=(radius,), xtol=1e-12)
    assert abs(mars_residual(root, radius)) < 1e-12 and abs(root - expected_root) < 1e-7
    assert mars_residual(0.999*root, radius) < 0 < mars_residual(1.001*root, radius)
    print(f"        {label}: {root:.6f} eV.")
print("      These comparisons use the same precession data. A full orbital fit remains open.")

# 4C. Cassini at the June 2002 conjunction (Bertotti, Iess & Tortora, Nature 425, Fig. 1).
# Near alignment, take r_Cas ~ 8.43 AU geocentric minus 1.016 AU for Earth.
# This fixed-endpoint line integral estimates the transverse delay gradient
# in a spherical focusing model. It omits the asymmetric wake and the
# spacecraft motion needed for the full two-way Doppler signal.
b_cas = 1.6 * R_sun
r_E_cas = 1.016 * AU_m
r_Cas = (8.43 - 1.016) * AU_m
v_inf_sun = 220e3
r_focus = 2 * G_SI * M_sun / v_inf_sun**2


def M_enc_BHL_sph(r):
    # rho(u) = rho_MW sqrt(1 + r_focus/u). The change u = r*x^2
    # removes the apparent endpoint singularity from the mass integral.
    return 8*np.pi*rho_sub_MW*r**3 * integrate_relative(
        lambda x: x**4 * np.sqrt(x*x + r_focus/r), 1.0
    )


def gamma_leg(r_endpoint):
    # With z = b sinh(t), r = b cosh(t), the extra delay gradient
    # normalized by 2 GM_sun/(c^3 b) becomes integral M(<r)/M_sun sech^2(t) dt.
    return integrate_relative(
        lambda t: M_enc_BHL_sph(b_cas*np.cosh(t)) / (M_sun*np.cosh(t)**2),
        np.arccosh(r_endpoint / b_cas)
    )


dgamma_est_BHL = gamma_leg(r_E_cas) + gamma_leg(r_Cas)
assert np.isclose(dgamma_est_BHL, 1.82213087e-21, rtol=1e-7, atol=0.0)
M_enc_bhl_cas = M_enc_BHL_sph(r_Cas)
slip_phi_grad = (alpha_q**2) * ((G_SI * M_enc_bhl_cas / (r_Cas * c_SI**2))**2) / (G_SI * M_sun / (b_cas * c_SI**2))
assert slip_phi_grad < 1e-30

print("\n  4C) [CONDITIONAL ESTIMATE] Cassini conjunction, 8.43 AU geocentric, r_E ~ 1.016 AU, r_Cas ~ 7.414 AU, b = 1.6 R_sun.")
print(f"      Spherical focusing proxy at fixed substrate density and 220 km/s, |Delta gamma_est| ~ {dgamma_est_BHL:.3e}.")
print(f"      Local gradient slip scale ~ {slip_phi_grad:.2e}.")
for scale, expected_cs, expected_gamma in [(M_8p5, 4454.595, 1.8494843e-19), (M_200, 8.047, 5.6688494e-14)]:
    # Separate A/r reference profile, omitting envelope self-gravity.
    A_hyd = 2*rg_sun*rho_star(scale)
    dgamma_est_hyd = (2*np.pi*A_hyd*b_cas**2 / M_sun) * (
        np.arccosh(r_E_cas/b_cas) + np.arccosh(r_Cas/b_cas)
    )
    local_ratio = rho_sub_MW / rho_star(scale)
    eps_MW = 2*local_ratio / (1 + np.sqrt(1 + 3*local_ratio))
    cs_MW = c_SI*np.sqrt(eps_MW / (2.0 + 3.0 * eps_MW))
    assert abs(cs_MW - expected_cs) < 0.02
    assert np.isclose(dgamma_est_hyd, expected_gamma, rtol=1e-7, atol=0.0)
    print(f"      {scale:g} eV, c_s,MW ~ {cs_MW:.2f} m/s. A/r reference, |Delta gamma_est| ~ {dgamma_est_hyd:.3e}.")
print("      Full asymmetric wake and two-way Doppler trajectory fit remain OPEN.")

# 4D. Diagnostic comparison only. A constant incident flow across the
# Hoyle-Lyttleton disk sets a throughput scale. A regular star has no sink
# in this model. The static profiles below describe hypothetical end states.
print("\n  4D) Solar substrate mass budget for a prescribed 4.57 Gyr of incident flow.")
mass_through = np.pi*r_focus**2*rho_sub_MW*v_inf_sun*(4.57e9*yr_s)
p_ram = rho_sub_MW*v_inf_sun**2
np.testing.assert_allclose([mass_through, p_ram], [1.60325191e21, 2.58842511e-11], rtol=1e-8, atol=0)
print(f"      R_HL = {r_focus/AU_m:.6f} AU, throughput = {mass_through:.6g} kg, ram pressure = {p_ram:.6g} Pa.")


def mass_budget(R, scale_eV):
    """Total envelope mass and pressure at a_Mars for the same finite R."""
    assert R >= R_aphelion
    mass = envelope_mass(R, R, scale_eV)
    k = k_eff(scale_eV)
    eps_a = 2*rg_sun/a_mars * profile_ratio(a_mars, k, R)
    pressure = rho_star(scale_eV)*c_SI**2*eps_a**2/4
    assert profile_ratio(R, k, R) == 0
    # M(R) / M_chord = 6*(z/sin(z) - 1)/z^2. Use its expansion to avoid
    # cancellation. The omitted term starts at 31*z^4/2520.
    mass_chord = (4*np.pi/3)*rg_sun*rho_star(scale_eV)*R**2
    z = k*R
    assert z < 2e-4
    assert np.isclose(mass, mass_chord*(1 + 7*z**2/60), rtol=1e-12, atol=0)
    return mass, pressure


for scale in scales_eV:
    # Infer the zero-pressure radius if a prescribed 10% were retained.
    # Use the chord radius to bracket the exact sine-profile solution.
    target = 0.10 * mass_through
    R_chord = np.sqrt(3*target/(4*np.pi*rg_sun*rho_star(scale)))
    R_10 = brentq(lambda R: envelope_mass(R, R, scale)/target - 1, 0.5*R_chord, 1.5*R_chord)
    p_ref = rho_star(scale)*c_SI**2*(rg_sun/a_mars)**2
    print(f"      {scale:g} eV. A/r reference pressure at a_Mars = {p_ref:.6g} Pa.")
    for label, R in [("Mars aphelion", R_aphelion), ("Saturn semimajor axis", R_sat), ("10% assumed retention", R_10)]:
        mass, p_a = mass_budget(R, scale)
        fraction = mass / mass_through
        assert 0 < p_a < p_ref
        if R == R_aphelion:
            np.testing.assert_allclose([mass, p_a], np.array([1.42625683e20, 1.02199763e-8])*(scale/200)**4,
                                       rtol=1e-8, atol=0)
        if R == R_10:
            assert np.isclose(fraction, 0.10, rtol=1e-12, atol=0)
        print(f"        {label}, R = {R/AU_m:.7g} AU. Mass = {mass:.6g} kg, "
              f"mass/throughput = {fraction:.6g}, P(a_Mars) = {p_a:.6g} Pa.")
print("      P(R) = 0 for each truncated profile. Capture and survival in a moving flow remain OPEN.")

# 4E. Hold the prescribed exposure time, local substrate density and cutoff
# fixed. Only the relative speed varies. The classical point-source area
# gives M_pass proportional to v^(-3). Focusing alone does not bind charge.
print("\n  4E) Sensitivity of the required mass fraction to the incident speed.")
speeds = 1e3*np.array([20.0, 100.0, 220.0, 350.0])  # m/s
mass_pass = mass_through*(v_inf_sun/speeds)**3
v_surface = np.sqrt(2*G_SI*M_sun/R_sun)  # R_HL = R_sun


def solar_throughput(speed):
    """Formal mass across the Hoyle-Lyttleton disk over the same 4.57 Gyr."""
    radius = 2*G_SI*M_sun/speed**2
    return np.pi*radius**2*rho_sub_MW*speed*(4.57e9*yr_s)


np.testing.assert_allclose(mass_pass, solar_throughput(speeds), rtol=1e-13, atol=0)
assert np.all(np.diff(mass_pass) < 0) and np.all(speeds < v_surface)
print(f"      {'Trial speed (km/s)':29s}" + " ".join(f"{v/1e3:12g}" for v in speeds))
print(f"      {'Incident mass (kg)':29s}" + " ".join(f"{m:12.6g}" for m in mass_pass))
print(f"      R_HL equals the solar radius at {v_surface/1e3:.3f} km/s.")
for scale, expected_speeds in [(M_8p5, (33228.09547, 10383.50367)), (M_200, (492.82268, 154.00299))]:
    for label, R, expected_speed in zip(("Mars aphelion", "Saturn semimajor axis"),
                                        (R_aphelion, R_sat), expected_speeds):
        mass = envelope_mass(R, R, scale)
        required = mass/mass_pass
        v_one = v_inf_sun*np.cbrt(mass_through/mass)
        np.testing.assert_allclose(required, (speeds/v_one)**3, rtol=1e-13, atol=0)
        assert abs(v_one/1e3 - expected_speed) < 1e-5
        assert np.isclose(solar_throughput(v_one), mass, rtol=1e-13, atol=0)
        assert solar_throughput(0.99*v_one) > mass > solar_throughput(1.01*v_one)
        assert (v_one > v_surface) == (scale == M_8p5)
        print(f"      {scale:g} eV {label:<22s}" + " ".join(f"{f:12.6g}" for f in required))
        print(f"        Formal M_min/M_pass = 1 at {v_one/1e3:.6g} km/s, R_HL/R_sun = {(v_surface/v_one)**2:.6g}.")
print("      Both 8.5 eV crossings extrapolate the point-source formula inside the Sun.")
print("      The cold-flow estimate also loses accuracy near the sound speed.")
print("\nModule 13 test3 completed the scoped symbolic and numerical checks.")
