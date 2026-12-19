"""Module 13. Static stellar envelopes and steady black hole accretion in RefG v6.

The local phase calculation freezes the modulus and the Schwarzschild metric.
The stellar comparison assumes a static, weak-field density profile. The black
hole checks compare a regular transonic flow with three prescribed supplies.
The 8.5 eV conditional profile crossing and the 200 eV and 1 keV examples
use the same substrate equations. A flux above the critical value cannot
cross the sonic radius on this fixed background.
Global cosmological matching and the dynamics of a moving accretor remain open.
See test1 for TDiff and test3 for static self-gravity, orbits and Cassini.
"""

import numpy as np
import sympy as sp
from scipy.optimize import brentq

if not __debug__:
    raise RuntimeError("Run this script without -O to enable the checks.")

# ==============================================================================
# SI constants and fiducial cosmological and Galactic densities
# ==============================================================================
c_SI = 2.99792458e8          # m/s
G_SI = 6.67430e-11           # m^3 / (kg s^2)
hbar_SI = 1.054571817e-34    # J s
eV_J = 1.602176634e-19       # J / eV
M_sun = 1.98847e30           # kg
AU_m = 1.495978707e11        # m
kpc_m = 3.08567758149e19     # m
yr_s = 365.25 * 86400.0
h = 0.674
H0_SI = h * 100e3 / (1e3 * kpc_m)  # s^-1 (~2.184e-18 s^-1)

# Conversion: 1 eV^4 in kg/m^3:
#   rho_SI = (E_eV * eV_J)^4 / (hbar_SI^3 * c_SI^5)
eV4_to_kgm3 = (eV_J**4) / (hbar_SI**3 * c_SI**5)
rho_crit0 = 3 * H0_SI**2 / (8 * np.pi * G_SI)       # ~8.53e-27 kg/m^3
# Both densities are illustrative inputs. The local value is a proxy even
# when used at Sgr A*. The physical density parameter is omega_sub = Omega_sub0 h^2.
Omega_sub0 = 0.265
omega_sub = Omega_sub0 * h**2
rho_sub0 = Omega_sub0 * rho_crit0
rho_sub_MW = 0.3e9 * eV_J / (c_SI**2 * 1e-6)    # 0.3 GeV/cm^3 ~ 5.35e-22 kg/m^3
assert np.isclose(omega_sub, 0.12038314, rtol=1e-14, atol=0)
# Pitjev & Pitjeva (2013, arXiv:1306.5534, Table 7, p. 15) upper bounds (1 g/cm^3 = 1000 kg/m^3):
rho_ephem_earth = 1.4e-16                            # kg/m^3 (Earth, 1.000 AU: < 1.4e-19 g/cm^3)
rho_ephem_mars  = 1.4e-17                            # kg/m^3 (Mars,  1.524 AU: < 1.4e-20 g/cm^3)
rho_ephem_sat   = 1.1e-17                            # kg/m^3 (Saturn, 9.537 AU: < 1.1e-20 g/cm^3)

def sep(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def excitation(rho, M4):
    """Invert rho/M4 = eps * (1 + 3 eps / 4) without subtracting nearby values."""
    ratio = rho / M4
    return 2.0 * ratio / (1.0 + np.sqrt(1.0 + 3.0 * ratio))


def critical_point(b):
    """Return (y_c, eps_c, Phi_crit) at b = eps_inf >= 0, including its zero limit."""
    # Positive root of 2 b y^2 + (1 - 6 b) y - 6 = 0.
    # Rationalization removes the cancellation at small b.
    d = 1.0 - 6.0 * b
    disc = np.sqrt(d**2 + 48.0 * b)
    yc = 12.0 / (disc + d) if d >= 0 else (disc - d) / (4.0 * b)
    ec = (1 + 6*b + np.sqrt((1 + 6*b)**2 + 24*b)) / 6.0
    cs2 = ec / (2.0 + 3.0 * ec)
    vc2 = cs2 / (1.0 + 3.0 * cs2)
    flux = yc**2 * ec * np.sqrt((1.0 + ec) * vc2)
    assert np.isclose(yc, (1.0 + 3.0 * cs2) / (2.0 * cs2), rtol=1e-13, atol=0)
    assert np.isclose(flux, flux_ceiling(yc, b), rtol=1e-13, atol=0)
    return yc, ec, flux


def flux_ceiling(y, b):
    """Maximum shift flux at fixed radius y > 2."""
    return np.sqrt((4.0 / 27.0) * y**4 * (b + 2.0 / y)**3) / (1.0 - 2.0 / y)


def exterior_roots(y, b, flux):
    """Two positive excitations away from a double root in the exterior."""
    # z = f eps / A lies in (0,1). The lower and upper roots straddle z = 2/3.
    f = (y - 2.0) / y
    A = b + 2.0 / y
    delta = flux**2 * f**2 / (y**4 * A**3)
    assert y > 2 and 0 < delta < 4.0 / 27.0
    z = np.sort(np.roots([-1.0, 1.0, 0.0, -delta]))
    assert np.isrealobj(z) and z[0] < 0 < z[1] < 2.0/3.0 < z[2] <= 1.0 + 1e-14
    eps = z[1:] * A / f
    # Recover |u^r| from current conservation to avoid cancellation at large y.
    ur = flux / (y**2 * eps * np.sqrt(1 + eps))
    np.testing.assert_allclose((1 + eps) * (f + ur**2), 1 + b, rtol=1e-11, atol=0)
    speed_sq = ur**2 / (f + ur**2)
    cs_sq = eps / (2.0 + 3.0 * eps)
    assert speed_sq[0] > cs_sq[0] and speed_sq[1] < cs_sq[1]
    return eps


def bh_mass_rate(rg, M4, b, flux):
    """Return the steady ingoing energy flux divided by c^2 in kg/s."""
    # T^r_t in c=1 units is (rho + P) |u^r| |u_t| with
    # |u_t| = sqrt((1 + b) / (1 + eps)). M4 here is a mass density in SI.
    return 4.0 * np.pi * rg**2 * c_SI * M4 * np.sqrt(1.0 + b) * flux


sep("PART 1. Steady spherical phase flow on fixed Schwarzschild")

# In units c = 1, y = r/r_g, r_g = GM/c^2 and f = 1 - 2/y.
# For theta = sqrt(2 X_inf) [t + psi(r)] and v = |u^r|, the two integrals are
# (1 + eps)(f + v^2) = 1 + b and Phi = y^2 eps sqrt(1 + eps) v.
# The Bernoulli parameter b is the outer excitation only for a fluid at rest there.
y_s, eps_s, einf_s = sp.symbols("y eps b", positive=True)
f_y = 1 - 2 / y_s
cs2_eps = eps_s / (2 + 3 * eps_s)
ur2 = (1 + einf_s) / (1 + eps_s) - f_y
flux_sq = sp.factor(y_s**4 * eps_s**2 * (1 + eps_s) * ur2)
assert sp.simplify(flux_sq - y_s**4 * eps_s**2 * (einf_s + 2/y_s - f_y * eps_s)) == 0

# At each radius, the cubic peaks where the local static observer measures
# v_phys^2 = v^2 / (f + v^2) = c_s^2. Its maximum has a unique minimum in y > 2.
eps_peak = 2 * (einf_s + 2 / y_s) / (3 * f_y)
assert sp.simplify(sp.diff(flux_sq, eps_s).subs(eps_s, eps_peak)) == 0
assert sp.simplify((ur2 / (f_y + ur2) - cs2_eps).subs(eps_s, eps_peak)) == 0
# The upper root at ANY finite exterior matching radius is subsonic.
# A continuous path from the finite horizon root must cross the peak.
A_y = einf_s + 2/y_s
sonic_difference = 2*(1 + eps_s)*(A_y - 3*f_y*eps_s/2)
assert sp.simplify((1 + einf_s)*(2 + 3*eps_s)*(ur2/(f_y + ur2) - cs2_eps)
                   - sonic_difference) == 0
Phi_max_sq = sp.factor(flux_sq.subs(eps_s, eps_peak))
dPhi_dy = sp.factor(sp.diff(Phi_max_sq, y_s))
critical_poly = 2 * einf_s * y_s**2 + (1 - 6 * einf_s) * y_s - 6
assert sp.simplify(dPhi_dy - 8*y_s**2*(einf_s*y_s + 2)**2 * critical_poly / (27*(y_s-2)**3)) == 0
print(f"  d(Phi_max^2)/dy = {dPhi_dy}")

# Independent sonic-point form. Solving both logarithmic flow equations at
# their regular critical point yields y_c = (1 + 3 c_s^2)/(2 c_s^2).
cs2_sym = sp.Symbol("cs2", positive=True)
yc_expr = (1 + 3 * cs2_sym) / (2 * cs2_sym)
fc_expr = 1 - 2 / yc_expr
vc2_expr = sp.simplify(cs2_sym * fc_expr / (1 - cs2_sym))
assert sp.simplify(fc_expr + vc2_expr - 1 / (1 + 3 * cs2_sym)) == 0
bern_c = (1 + eps_s) / (1 + 3 * cs2_eps) - (1 + einf_s)
assert sp.simplify(2*(1 + 3*eps_s)*bern_c - (3*eps_s**2 - (1+6*einf_s)*eps_s - 2*einf_s)) == 0
eps_c_pos = (1 + 6*einf_s + sp.sqrt((1 + 6*einf_s)**2 + 24*einf_s)) / 6
eps_c_lim = sp.limit(eps_c_pos, einf_s, 0)
cs2_c_lim = sp.simplify(cs2_eps.subs(eps_s, eps_c_lim))
yc_lim = sp.simplify(yc_expr.subs(cs2_sym, cs2_c_lim))
vc_lim = sp.sqrt(sp.simplify(vc2_expr.subs(cs2_sym, cs2_c_lim)))
Phi_crit_lim = sp.simplify(yc_lim**2 * eps_c_lim * sp.sqrt(1 + eps_c_lim) * vc_lim)
assert eps_c_lim == sp.Rational(1, 3) and cs2_c_lim == sp.Rational(1, 9)
assert yc_lim == 6 and Phi_crit_lim == 4
print(f"  b -> 0+ gives eps_c = {eps_c_lim}, c_s,c = c/3, y_c = {yc_lim}, |u^r_c| = {vc_lim}, Phi_crit = {Phi_crit_lim}")
for b in (0.0, 1e-20, 1e-6, 0.01):
    yc, ec, flux = critical_point(b)
    for y in (2.5, 4.0, 6.0, 10.0, 1e3, 1e5, 2e6, 1e8):
        assert flux_ceiling(y, b) >= flux * (1 - 1e-13)
    print(f"  b = {b:.2g}  y_c = {yc:.9f}  eps_c = {ec:.9f}  Phi_crit = {flux:.9f}")

# For b > 0, a regular future horizon selects the lower root. Homogeneity
# at infinity selects the upper root. Only at Phi_crit can the roots join
# smoothly (Frolov 2004, hep-th/0404216, section III).
b = 0.01
yc, _, critical_flux = critical_point(b)
assert np.isclose(yc, 5.69332115399, rtol=1e-12, atol=0)
assert np.isclose(critical_flux, 4.17647464856, rtol=1e-12, atol=0)
# Reconstruct T^r_t on both sides of the sonic point. At this finite b
# the energy per unit shift current is measurably different from unity.
for y in (4.0, 10.0):
    lo, hi = exterior_roots(y, b, critical_flux)
    eps = lo if y < yc else hi
    f = 1 - 2 / y
    ur = np.sqrt((1 + b) / (1 + eps) - f)
    enthalpy = eps * (1 + 0.75 * eps) + eps**2 / 4  # (rho + P) / M^4
    flux_energy = y**2 * enthalpy * ur * np.sqrt(f + ur**2)
    assert np.isclose(bh_mass_rate(1, 1, b, critical_flux) / (4 * np.pi * c_SI),
                      flux_energy, rtol=1e-12, atol=0)
for flux in (critical_flux / 2, critical_flux):
    near, divergent = exterior_roots(2 + 1e-8, b, flux)
    assert np.isclose(near, flux / (4*np.sqrt(1 + b)), rtol=1e-7, atol=0)
    assert divergent > 1e8
    y_far = 1e8
    dilute, outer = exterior_roots(y_far, b, flux)
    assert np.isclose(dilute, flux / (y_far**2 * np.sqrt(b)), rtol=2e-6, atol=0)
    assert np.isclose(outer, b, rtol=3e-6, atol=0)
lo, hi = exterior_roots(yc, b, critical_flux / 2)
assert lo < hi
print("  Subcritical flow has separate horizon-regular and homogeneous outer roots.")
print("  Smooth matching at both boundaries requires the critical flux in this model.")

sep("PART 2. Static solar exterior, zero radial flux")

# A regular stellar centre with a conserved current and no sink requires Phi=0.
# At fixed X0, the static exterior has eps = (b + 2/y) / (1 - 2/y).
# At b=0 the static and critical accreting solutions coincide at leading
# weak-field order only. The latter is regular at a black hole horizon.
eps_static = (einf_s + 2/y_s) / f_y
assert sp.simplify(flux_sq.subs(eps_s, eps_static)) == 0
assert sp.simplify(flux_sq.subs({einf_s: 0, eps_s: 2/y_s})) == 16
assert sp.simplify(eps_static.subs(einf_s, 0) - 2/y_s - 4/(y_s*(y_s-2))) == 0
assert sp.limit(eps_static, y_s, 2, dir="+") == sp.oo

# At the two illustrative M87* radii compare exact cold test solutions.
# An almost hydrostatic outer profile can carry a nonzero constant flux.
rg_m87 = G_SI * 6.5e9 * M_sun / c_SI**2
for radius_pc in (81.1, 162.2):
    y = radius_pc*kpc_m/(1e3*rg_m87)
    f = 1 - 2/y
    rest, acc = 2/(y-2), 2/y
    v_radial = 2/np.sqrt(y*(y+2))
    flux_acc = y**2 * acc * np.sqrt(1 + acc) * v_radial
    assert np.isclose(flux_acc, 4., rtol=1e-13, atol=0.)
    speed = v_radial/np.sqrt(f + v_radial**2)
    mach = speed/np.sqrt(acc/(2 + 3*acc))
    assert 0 < rest/acc - 1 < 8e-6 and 0 < mach < .004
    # Half-critical current has two separated roots at these same radii.
    lower, upper = exterior_roots(y, 0., 2.)
    assert lower < 2*acc/(3*f) < acc < upper < rest
    print(f"  {radius_pc:g} pc: relative excitation gap={rest/acc-1:.7g}, "
          f"critical speed={speed*c_SI/1e3:.6g} km/s, Mach={mach:.7g}")

# Leading weak-field stationary Bernoulli integral from the phase frequency.
# Lapse = 1 + potential, X0/X0_bg = exp(2 alpha_q dx), speed measured locally.
order, potential, alpha_q, dx, speed2 = sp.symbols("t Phi alpha_q dx speed2")
frequency_sq = (1 + order*eps_s)*(1 + order*potential)**2 * sp.exp(2*alpha_q*dx*order)/(1 - order*speed2)
assert sp.diff(frequency_sq, order).subs(order, 0) == eps_s + speed2 + 2*potential + 2*alpha_q*dx

r_g_sun = G_SI * M_sun / c_SI**2
M4_200 = 200.0**4 * eV4_to_kgm3
u_earth = 2.0 * r_g_sun / AU_m
# Scale diagnostics for the leading compression term rho = M^4 * 2 r_g / r.
# Large values of either ratio signal a breakdown of that approximation.
# The 200 eV benchmark is illustrative (v6 manuscript, line 375).
print("  Domain checks for the 1 AU compression-only estimate")
for M_sub_eV in (8.5, 200.0, 1e3, 1e4, 1e6, 1e-2):
    M4_SI = M_sub_eV**4 * eV4_to_kgm3
    eps_inf = excitation(rho_sub0, M4_SI)
    ratio_background = eps_inf / u_earth
    ratio_selfgravity = 4.0 * np.pi * M4_SI * r_g_sun * AU_m**2 / M_sun
    print(f"  {M_sub_eV:8.2e} eV  b/(2r_g/r) = {ratio_background:.3e}  "
          f"formal M_compression/M_sun = {ratio_selfgravity:.3e}")
    if ratio_selfgravity >= 1:
        print("    Outside the test-fluid regime. Self-gravity dominates this extrapolation.")
    if ratio_background >= 1:
        print("    Outside the compression-dominated regime. The background term dominates.")

# Compare the static test-fluid estimates at each planet's own radius.
# The Table 7 limits are inferred from perihelion uncertainties. See test3 for
# the boundary-dependent self-gravitating solution and the orbital calculation.
for M_sub_eV in (8.5, 200.0):
    print(f"  Static test-fluid comparison at {M_sub_eV:g} eV (Pitjev & Pitjeva 2013, Table 7)")
    M4_SI = M_sub_eV**4 * eV4_to_kgm3
    b_cosmic = excitation(rho_sub0, M4_SI)
    for planet, a_AU, limit, expected_85, expected_200 in (
        ("Earth", 1.00000011, rho_ephem_earth, 1.707832e-4, 52.35),
        ("Mars", 1.52366231, rho_ephem_mars, 1.120873e-3, 343.56),
        ("Saturn", 9.53707032, rho_ephem_sat, 2.279113e-4, 69.86),
    ):
        u = u_earth / a_AU
        eps = (b_cosmic + u) / (1.0 - u)
        rho = M4_SI * eps * (1.0 + 0.75 * eps)
        if M_sub_eV == 8.5:
            assert np.isclose(rho / limit, expected_85, rtol=1e-6, atol=0)
        else:
            assert np.isclose(rho / limit, expected_200, rtol=0, atol=0.01)
        print(f"  {planet:6s}  {rho:.4e} kg/m^3  {rho/limit:.5g} times the tabulated density")

R_sg_200 = np.sqrt(c_SI**2 / (4.0 * np.pi * G_SI * M4_200))
print(f"  Static 1/r profile reaches M_enc/M = 1 at {R_sg_200/(1e-3*kpc_m):.4f} pc.")
print("  The static coupled envelope in test3 depends on its outer boundary condition.")
print("  Self-gravitating transonic accretion remains open.")


sep("PART 3. Black hole accretion benchmarks")

massive_holes = (("Sgr A*", 4.3e6), ("1e9 M_sun BH", 1e9), ("M87*", 6.5e9))
black_holes = (("10 M_sun BH", 10.0), *massive_holes)
scales_eV = (8.5, 200.0, 1e3)
age_yr = 13.8e9  # comparison interval for instantaneous M/Mdot
transonic_times = {}
M_sgra = 4.3e6 * M_sun
rg_sgra = G_SI * M_sgra / c_SI**2
pc_m = 1e-3 * kpc_m
y_1pc = pc_m / rg_sgra
ur_1pc = np.sqrt(2.0 / y_1pc)


def threshold_mass_solar(scale_eV):
    """Central mass at which M/Mdot_crit equals age_yr for the cosmic input."""
    rho_star = scale_eV**4 * eV4_to_kgm3
    b_cosmic = excitation(rho_sub0, rho_star)
    phi_c = critical_point(b_cosmic)[2]
    coeff = 4 * np.pi * G_SI**2 * rho_star * np.sqrt(1 + b_cosmic) * phi_c / c_SI**3
    return 1 / (coeff * age_yr * yr_s * M_sun)


for M_sub_eV in scales_eV:
    M4_SI = M_sub_eV**4 * eV4_to_kgm3
    b = excitation(rho_sub0, M4_SI)
    yc, ec, flux = critical_point(b)
    threshold = threshold_mass_solar(M_sub_eV)
    print(f"  Transonic test flow at {M_sub_eV:g} eV and cosmic b = {b:.4e}")
    print(f"    M/Mdot = {age_yr/1e9:g} Gyr at {threshold:.8g} M_sun")
    for name, M_msun in black_holes:
        mass = M_msun * M_sun
        rg = G_SI * mass / c_SI**2
        rate = bh_mass_rate(rg, M4_SI, b, flux)
        time_years = mass / rate / yr_s
        assert np.isclose(time_years * M_msun, threshold * age_yr, rtol=1e-13, atol=0)
        transonic_times[M_sub_eV, name] = time_years
        print(f"    {name:12s}  M/Mdot = {time_years:.8g} yr")

# The leading scaling at fixed central mass is M_sub^(-4). Keep the finite
# b correction above even where 1+b rounds to 1 in double precision.
for name, _ in black_holes:
    ratio = transonic_times[8.5, name] / transonic_times[200.0, name]
    assert np.isclose(ratio, (200 / 8.5)**4, rtol=1e-12, atol=0)
    ratio = transonic_times[200.0, name] / transonic_times[1e3, name]
    assert np.isclose(ratio, 625.0, rtol=1e-12, atol=0)
assert np.isclose(threshold_mass_solar(8.5), 1.14734342e8, rtol=1e-8, atol=0)
assert np.isclose(transonic_times[8.5, "Sgr A*"], 3.68217190e11, rtol=1e-8, atol=0)
assert np.isclose(transonic_times[8.5, "1e9 M_sun BH"], 1.58333392e9, rtol=1e-8, atol=0)
assert np.isclose(transonic_times[8.5, "M87*"], 2.43589833e8, rtol=1e-8, atol=0)
assert np.isclose(transonic_times[1e3, "Sgr A*"], 1922.116746, rtol=1e-8, atol=0)
assert np.isclose(transonic_times[1e3, "M87*"], 1.271554155, rtol=1e-8, atol=0)
age_crossings_eV = {"Sgr A*": 19.31857859, "1e9 M_sun BH": 4.94700424, "M87*": 3.09823206}
for name, M_msun in massive_holes:
    # Recompute b at each trial scale, then check the root against the
    # direct flux at this mass. An instantaneous timescale is no growth law.
    age_scale = brentq(lambda E: threshold_mass_solar(E) - M_msun, 1.0, 200.0)
    assert np.isclose(age_scale, age_crossings_eV[name], rtol=1e-8, atol=0)
    mass = M_msun * M_sun
    M4_SI = age_scale**4 * eV4_to_kgm3
    b = excitation(rho_sub0, M4_SI)
    rate = bh_mass_rate(G_SI * mass / c_SI**2, M4_SI, b, critical_point(b)[2])
    assert np.isclose(mass / (rate * yr_s), age_yr, rtol=1e-11, atol=0)
    assert threshold_mass_solar(0.999*age_scale) > M_msun > threshold_mass_solar(1.001*age_scale)
    print(f"  {name:12s}  M/Mdot_crit = {age_yr/1e9:g} Gyr for M_sub = {age_scale:.8g} eV.")


def hl_trial(mass, speed):
    """Classical wind cross section at the adopted local substrate density.

    Edgar (2004, astro-ph/0406166, Eqs. 6-7). Returns metres and kg/s.
    """
    radius = 2 * G_SI * mass / speed**2
    return radius, np.pi * radius**2 * rho_sub_MW * speed


# Alternative supply assumptions for Sgr A*.
v_inf_sgra = 100e3
R_HL, rate_HL = hl_trial(M_sgra, v_inf_sgra)
rate_spherical = 4.0 * np.pi * R_HL**2 * rho_sub_MW * v_inf_sgra
time_HL_gyr = M_sgra / rate_HL / yr_s / 1e9
time_spherical_gyr = M_sgra / rate_spherical / yr_s / 1e9
assert np.isclose(time_HL_gyr, 123.79, rtol=1e-4, atol=0)
assert np.isclose(time_HL_gyr / time_spherical_gyr, 4.0, rtol=1e-13, atol=0)
print(f"  At 100 km/s and R_HL = {R_HL/pc_m:.2f} pc, Sgr A* timescales are")
print(f"    Hoyle-Lyttleton cross section  {time_HL_gyr:.2f} Gyr")
print(f"    Spherical supply at R_HL      {time_spherical_gyr:.2f} Gyr")


def supply_fluxes(scale_eV):
    """Map alternative prescribed supplies to the inner model at a common b."""
    rho_star = scale_eV**4 * eV4_to_kgm3
    b_local = excitation(rho_sub_MW, rho_star)
    rate_unit = bh_mass_rate(rg_sgra, rho_star, b_local, 1.0)
    # At 1 pc the imposed |u^r|^2 = 2/y implies b = eps there. For both
    # wind estimates, assigning this same b to the inner flow is a trial
    # boundary condition. A capture cross section cannot determine b.
    return b_local, {
        "Hoyle-Lyttleton": rate_HL / rate_unit,
        "Sphere at R_HL": rate_spherical / rate_unit,
        "Free fall at 1 pc": y_1pc**2 * b_local * np.sqrt(1 + b_local) * ur_1pc,
    }


def supply_excess(scale_eV, case):
    b_local, imposed = supply_fluxes(scale_eV)
    return imposed[case] / critical_point(b_local)[2] - 1


# Reference values for Phi/Phi_c at 8.5 eV and for the crossing scale in eV.
supply_references = {
    "Hoyle-Lyttleton": (2.97445278, 11.16273707),
    "Sphere at R_HL": (11.8978111, 15.78649416),
    "Free fall at 1 pc": (1.67246894, 9.66625930),
}
for M_sub_eV in scales_eV:
    M4_SI = M_sub_eV**4 * eV4_to_kgm3
    b_local, supplies = supply_fluxes(M_sub_eV)
    yc, _, phi_c = critical_point(b_local)
    print(f"  Sgr A* at {M_sub_eV:g} eV with local b = {b_local:.5e}, Phi_c = {phi_c:.12g}")
    if M_sub_eV == 8.5:
        assert np.isclose(b_local, 4.41575492e-10, rtol=1e-8, atol=0)
        assert np.isclose(phi_c - 4, 18 * b_local, rtol=1e-6, atol=0)
        for case, (reference, _) in supply_references.items():
            assert np.isclose(supplies[case] / phi_c, reference, rtol=1e-8, atol=0)

    # The prescribed state exists at 1 pc even when it cannot extend to the
    # horizon. At y_c, z=f eps/A must obey z^2(1-z)=delta <= 4/27.
    flux_1pc = supplies["Free fall at 1 pc"]
    inner, _ = exterior_roots(y_1pc, b_local, flux_1pc)
    assert np.isclose(inner, b_local, rtol=1e-10, atol=0)
    rate_1pc = bh_mass_rate(rg_sgra, M4_SI, b_local, flux_1pc)
    time_1pc_gyr = M_sgra / rate_1pc / yr_s / 1e9
    assert np.isclose(time_1pc_gyr, 220.2, rtol=5e-4, atol=0)
    print(f"    At 1 pc, M/Mdot_supplied = {time_1pc_gyr:.1f} Gyr")
    for case, phi in supplies.items():
        delta = phi**2 * (1 - 2 / yc)**2 / (yc**4 * (b_local + 2 / yc)**3)
        if phi > phi_c:
            assert M_sub_eV == 8.5 and delta > 4 / 27
            roots = np.roots([-1.0, 1.0, 0.0, -delta])
            assert not np.any(np.isreal(roots) & (roots.real > 0))
            result = "no positive root at y_c"
        else:
            assert M_sub_eV in (200.0, 1e3) and delta < 4 / 27
            lo, hi = exterior_roots(yc, b_local, phi)
            assert lo < hi
            result = "separate inner and outer roots"
        print(f"    {case:18s}  Phi = {phi:.7g}  Phi/Phi_c = {phi/phi_c:.8g}  {result}")

    if flux_1pc < phi_c:
        eps_hor = flux_1pc / (4 * np.sqrt(1 + b_local))
        rho_hor = M4_SI * eps_hor * (1 + 0.75 * eps_hor)
        near, _ = exterior_roots(2 + 1e-8, b_local, flux_1pc)
        assert np.isclose(near, eps_hor, rtol=1e-7, atol=0)
        print(f"    Horizon for prescribed 1 pc flux  eps = {eps_hor:.4e}  rho = {rho_hor:.4e} kg/m^3")

    # Extrapolate the weak-field excess 2 r_g rho_star / r as a diagnostic.
    # Frolov Eq. (21) gives R_i = 2 r_g / b for a separate resting exterior.
    # Where the excess mass approaches M, the fixed metric loses validity.
    R_sg = c_SI / np.sqrt(4 * np.pi * G_SI * M4_SI)
    R_i = 2 * rg_sgra / b_local
    _, eps_outer = exterior_roots(R_i / rg_sgra, b_local, phi_c)
    assert np.isclose(eps_outer, 2 * b_local, rtol=1e-9, atol=0)
    mass_ratios = (np.array([pc_m, R_HL, R_i]) / R_sg)**2
    if M_sub_eV == 8.5:
        np.testing.assert_allclose([R_sg / pc_m, R_i / pc_m], [304.83844, 932.02230], rtol=1e-7, atol=0)
        np.testing.assert_allclose(mass_ratios, [1.07612e-5, 1.47233e-4, 9.34788], rtol=1e-5, atol=0)
    else:
        assert 1 < mass_ratios[0] < mass_ratios[1] < mass_ratios[2]
    print(f"    Resting exterior diagnostic  R_sg = {R_sg/pc_m:.7g} pc  R_i = {R_i/pc_m:.7g} pc")
    print(f"    Extrapolated excess mass / M at 1 pc, R_HL and R_i  {mass_ratios}")

for case, (_, reference) in supply_references.items():
    crossing = brentq(supply_excess, 8.5, 200.0, args=(case,))
    assert np.isclose(crossing, reference, rtol=1e-8, atol=0)
    assert abs(supply_excess(crossing, case)) < 1e-11
    print(f"  {case:18s}  prescribed Phi = Phi_c at {crossing:.8g} eV")
    if case == "Free fall at 1 pc":
        # Equality fixes the flux. At y > y_c the smooth transonic inflow
        # needs the upper root, whereas the prescribed state is supersonic.
        b_cross, _ = supply_fluxes(crossing)
        yc, _, phi_c = critical_point(b_cross)
        lo, hi = exterior_roots(y_1pc, b_cross, phi_c)
        assert y_1pc > yc and np.isclose(lo, b_cross, rtol=1e-10, atol=0)
        assert hi > 1000 * b_cross
        print(f"    At 1 pc, prescribed eps = {lo:.6g}, transonic exterior eps = {hi:.6g}")
print("  Equality of fluxes alone leaves the radial branch and dynamical matching open.")


def compare_trial_rates(name, mass, scale_eV):
    """Hold the local density and trial b fixed across all masses and speeds."""
    rho_star = scale_eV**4 * eV4_to_kgm3
    b_local = excitation(rho_sub_MW, rho_star)
    phi_c = critical_point(b_local)[2]
    rg = G_SI * mass / c_SI**2
    rate_crit = bh_mass_rate(rg, rho_star, b_local, phi_c)
    t_crit = mass / (rate_crit * yr_s)
    print(f"  {name:12s}  {scale_eV:g} eV  Mdot_crit = {rate_crit*yr_s/M_sun:.7g} M_sun/yr"
          f"  t_crit = {t_crit/1e9:.7g} Gyr")

    # The HL rate and the critical rate both scale as mass squared. Fixed
    # physical radius instead gives free-fall speed proportional to sqrt(mass).
    rate_fixed = 4*np.pi*pc_m**2 * rho_star*b_local*(1 + b_local) * np.sqrt(2*G_SI*mass/pc_m)
    eta_fixed = rate_fixed / rate_crit
    _, sgra_flux = supply_fluxes(scale_eV)
    mass_ratio = mass / M_sgra
    assert np.isclose(eta_fixed, sgra_flux["Free fall at 1 pc"] / phi_c / mass_ratio**1.5,
                      rtol=1e-13, atol=0)
    v_age = (4*np.pi*G_SI**2 * mass * rho_sub_MW * age_yr * yr_s)**(1/3)
    assert np.isclose(mass / hl_trial(mass, v_age)[1] / yr_s, age_yr, rtol=1e-13, atol=0)
    print(f"    eta_1pc = {eta_fixed:.7g}  t_HL = {age_yr/1e9:g} Gyr at {v_age/1e3:.6g} km/s")
    for speed in (100e3, 220e3, 350e3):
        radius, rate = hl_trial(mass, speed)
        t_hl = mass / (rate * yr_s)
        eta = rate / rate_crit
        # Cancel G^2 M^2 algebraically and compare with the two rates.
        eta_direct = (rho_sub_MW/rho_star) * (c_SI/speed)**3 / (np.sqrt(1 + b_local) * phi_c)
        assert np.isclose(eta, eta_direct, rtol=1e-13, atol=0)
        assert np.isclose(t_crit / t_hl, eta, rtol=1e-13, atol=0)
        assert np.isclose(radius/R_HL, mass_ratio * (v_inf_sgra/speed)**2, rtol=1e-13, atol=0)
        assert np.isclose(t_hl/1e9, time_HL_gyr * (speed/v_inf_sgra)**3 / mass_ratio,
                          rtol=1e-13, atol=0)
        sphere_rate = 4*np.pi*radius**2 * rho_sub_MW * speed
        assert np.isclose(sphere_rate/rate_crit, 4*eta_direct, rtol=1e-13, atol=0)
        print(f"    {speed/1e3:.0f} km/s  R_HL = {radius/pc_m:.7g} pc"
              f"  Mdot_HL = {rate*yr_s/M_sun:.7g} M_sun/yr  t_HL = {t_hl/1e9:.7g} Gyr"
              f"  eta_HL = {eta:.7g}  eta_sphere = {sphere_rate/rate_crit:.7g}")


print("  Separate local trials. Extending the same density to each R_HL is an assumption.")
for name, M_msun in massive_holes:
    compare_trial_rates(name, M_msun * M_sun, 8.5)
print("  These rates leave the actual supply, duration and accretion history undetermined.")


sep("PART 4. Local scales and conditional comparisons")

# Silent TDiff has c_s=0. An interior stationary dust profile r^(-3/2)
# tends to zero outside and cannot set a finite homogeneous density at infinity.
v_inf_sun = 220e3
for M_sub_eV, expected_cs in ((8.5, 4454.5946), (200.0, 8.0461)):
    eps_local = excitation(rho_sub_MW, M_sub_eV**4 * eV4_to_kgm3)
    cs_mw = c_SI * np.sqrt(eps_local / (2.0 + 3.0 * eps_local))
    assert np.isclose(cs_mw, expected_cs, rtol=1e-5, atol=0)
    print(f"  RefG v6 at {M_sub_eV:g} eV  Galactic c_s = {cs_mw:.3f} m/s  Mach = {v_inf_sun/cs_mw:.3g}")
focusing = np.sqrt(1.0 + 2.0 * G_SI * M_sun / (AU_m * v_inf_sun**2))
print(f"  Spherical focusing proxy at 1 AU  rho/rho_MW = {focusing:.4f}")
print("  Stellar wake dynamics and full Solar System observables remain open.")
print("  See test3 for the conditional Cassini estimate and test1 for TDiff.")

# Quasi-static weak-field illustration. Phi_sub here is an assumed potential
# depth in units of c^2. A circular speed alone specifies a radial gradient.
alpha_q_v6 = -0.05
Phi_sub_proxy = -(v_inf_sun / c_SI)**2
dphi_over_Mpl_MW = 2.0 * alpha_q_v6 * Phi_sub_proxy
assert dphi_over_Mpl_MW > 0.0
print(f"  Assumed Phi_sub = {Phi_sub_proxy:.3e}  delta(phi)/M_Pl = {dphi_over_Mpl_MW:+.3e}")
print(f"  Substrate self-attraction multiplier = {1 + 2*alpha_q_v6**2:.4f}")

# The v6 Lambda_3 expression estimates the scale of an individual operator.
# These are separate environments, each at 200 eV.
b0 = excitation(rho_sub0, M4_200)
eps_mw = excitation(rho_sub_MW, M4_200)
eps_hor_1pc = (y_1pc**2 * eps_mw * ur_1pc) / 4.0
H0_eV = H0_SI * hbar_SI / eV_J
for loc, eps in (
    ("Cosmic background", b0),
    ("Galactic benchmark", eps_mw),
    ("Sgr A* horizon, prescribed 1 pc flux", eps_hor_1pc),
):
    scale = 200.0 * eps**(7.0/8.0) / ((1.0 + eps)**0.25 * (2.0 + 3.0*eps)**0.125)
    print(f"  {loc:36s}  eps = {eps:.3e}  Lambda_3 = {scale:.3e} eV  Lambda_3/H_0 = {scale/H0_eV:.3e}")

print("\nStatic, critical-flow and finite-radius benchmark checks completed.")
