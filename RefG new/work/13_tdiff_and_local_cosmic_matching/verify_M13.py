"""Module 13. Independent checks of the reduced TDiff and RefG v6 models.

M13-1/2: first integral, constant pressure, Kottler boundary and sound speed.
M13-3: fixed-modulus Schwarzschild flow, static solar profile, Mars minimum
and example supply rates. See test2 for the finite-background radial branches
and test3 for enclosed-mass quadratures and the conditional Cassini estimate.
M13-4/5: Newtonian polytrope radii and the sign of the modulus source.

Run with assertions enabled. Passing these checks establishes no global match
between a cosmological solution and a moving star or accreting black hole.
"""

import sympy as sp
import numpy as np

if not __debug__:
    raise RuntimeError("Run the verification suite without -O so assertions are active.")

# SI constants and fiducial cosmology. The local substrate density is a benchmark input.
c_SI = 2.99792458e8
G_SI = 6.67430e-11
hbar_SI = 1.054571817e-34
eV_J = 1.602176634e-19
M_sun = 1.98847e30
R_sun = 6.957e8
AU_m = 1.495978707e11
kpc_m = 3.08567758149e19
pc_m = 1e-3 * kpc_m
yr_s = 365.25 * 86400.0
H0_SI = 67.4e3 / (1e3 * kpc_m)
arcsec_rad = np.pi / (180.0 * 3600.0)

eV4_to_kgm3 = (eV_J**4) / (hbar_SI**3 * c_SI**5)
rho_crit0 = 3.0 * H0_SI**2 / (8.0 * np.pi * G_SI)
rho_sub0 = 0.265 * rho_crit0
rho_sub_MW = 0.3e9 * eV_J / (c_SI**2 * 1e-6)   # 0.3 GeV/cm^3 = 5.348e-22 kg/m^3

# Pitjev & Pitjeva (2013, arXiv:1306.5534, Table 7, p. 15) bounds:
rho_ephem_earth = 1.4e-16   # kg/m^3 (< 1.4e-19 g/cm^3 at 1.000 AU)
rho_ephem_mars  = 1.4e-17   # kg/m^3 (< 1.4e-20 g/cm^3 at 1.524 AU)
rho_ephem_sat   = 1.1e-17   # kg/m^3 (< 1.1e-20 g/cm^3 at 9.537 AU)
sig_pi_mars     = 3.7e-7    # arcsec/yr


def banner(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ------------------------------------------------------------------------------
# THEOREM M13-1: EXACT 4D TDiff FIRST INTEGRAL & UNIQUE CONSTANT-PRESSURE COUPLING
# ------------------------------------------------------------------------------
banner("THEOREM M13-1: 4D SCALAR-TDiff FIRST INTEGRAL & UNIQUE CONSTANT-PRESSURE COUPLING")
s, X_s, mu0, k0, k1 = sp.symbols("s X mu0 k0 k1", positive=True)
H_f = sp.Function("H")(s)
fk = s * H_f
# Check the two independent differential coefficients of
# s [d(f_k' X) - H dX] = d(s² H' X), allowing arbitrary ds and dX.
for variable, dX in ((s, 0), (X_s, 1)):
    lhs = s * (sp.diff(sp.diff(fk, s) * X_s, variable) - H_f * dX)
    rhs = sp.diff(s**2 * sp.diff(H_f, s) * X_s, variable)
    assert sp.simplify(lhs - rhs) == 0

# The following elimination assumes H' != 0.
X_b = -mu0 / (s**2 * sp.diff(H_f, s))
rho_b = sp.simplify((H_f - s * sp.diff(H_f, s)) * X_b)
P_b = sp.simplify((H_f + s * sp.diff(H_f, s)) * X_b)
assert sp.simplify(rho_b - P_b - 2 * mu0 / s) == 0
assert sp.simplify(rho_b + P_b - 2 * H_f * X_b) == 0
# Constant negative pressure on an interval fixes f_k up to a scale.
rho_L = sp.Symbol("rho_L", positive=True)
s0 = mu0 / rho_L
assert sp.simplify((P_b + rho_L) / (rho_L * X_b / mu0)
                   - (fk - (s - s0) * sp.diff(fk, s))) == 0
assert sp.simplify(sp.diff(fk / (s - s0), s) * (s - s0)**2
                   - ((s - s0) * sp.diff(fk, s) - fk)) == 0

H_constant = k0 / s - k1
X_constant = sp.simplify(X_b.subs(H_f, H_constant).doit())
rho_constant = sp.simplify(rho_b.subs(H_f, H_constant).doit())
P_constant = sp.simplify(P_b.subs(H_f, H_constant).doit())
assert X_constant == mu0 / k0
assert sp.simplify(P_constant + k1 * mu0 / k0) == 0
assert sp.simplify(rho_constant - (2 * mu0 / s - k1 * mu0 / k0)) == 0
assert sp.diff(P_constant, s) == 0
print("  [PASS] 4D Bianchi integral s^2 H'(s) X = -mu_0 verified (re-deriving arXiv:2504.02541 Eqs. 15-18, 25, 28).")

phi_st = sp.Symbol("phi_st", positive=True)
L_stueck = H_f.subs(s, phi_st) * X_s - mu0 / phi_st
eq_phi_st = sp.simplify(phi_st**2 * sp.diff(L_stueck, phi_st))
assert sp.simplify(eq_phi_st - (phi_st**2 * sp.diff(H_f.subs(s, phi_st), phi_st) * X_s + mu0)) == 0
print("  [PASS] The auxiliary-field equation reproduces the first integral (arXiv:2402.17422).")


# ------------------------------------------------------------------------------
# THEOREM M13-2: LOCAL MASS SOLUTIONS & TDiff SOUND SPEED
# ------------------------------------------------------------------------------
banner("THEOREM M13-2: LOCAL MASS SOLUTIONS & TDiff SOUND SPEED")
r, M_bh, Lam, X0 = sp.symbols("r M Lam X0", positive=True)
x_c, y_c, z_c = sp.symbols("x y z", real=True)
rr = sp.sqrt(x_c**2 + y_c**2 + z_c**2)
v_kott = sp.sqrt(2 * M_bh / rr + Lam * rr**2 / 3)
scale_T = k0 / k1
e_kott = sp.Matrix([
    [scale_T, 0, 0, 0],
    [v_kott * scale_T * x_c / rr, 1, 0, 0],
    [v_kott * scale_T * y_c / rr, 0, 1, 0],
    [v_kott * scale_T * z_c / rr, 0, 0, 1],
])
eta4 = sp.diag(-1, 1, 1, 1)
assert sp.simplify(e_kott.det() - k0 / k1) == 0
g_pt = sp.simplify((e_kott.T * eta4 * e_kott).subs({x_c: r, y_c: 0, z_c: 0}))
X_kott = sp.simplify(-sp.Rational(1, 2) * g_pt.inv()[0, 0] * (sp.sqrt(2 * X0) * scale_T)**2)
assert sp.simplify(X_kott - X0) == 0
assert sp.simplify(H_constant.subs(s, scale_T)) == 0
assert sp.simplify((rho_constant + P_constant).subs(s, scale_T)) == 0
print("  [PASS] Kottler boundary in PG coordinates, s=k0/k1, X=X0, f_k=0 and zero dust.")
print("         The pure scalar kinetic prefactor vanishes at fixed metric.")

# Non-silent quadratic deformation f_k(s) = k0 - k1*s + k2_r * s^2:
k2_r = sp.Symbol("k2_r", real=True)
H_def = k0 / s - k1 + k2_r * s
fk_def = k0 - k1 * s + k2_r * s**2
X_def = sp.simplify(X_b.subs(H_f, H_def).doit())
rho_def = sp.simplify(rho_b.subs(H_f, H_def).doit())
P_def = sp.simplify(P_b.subs(H_f, H_def).doit())
cs2_def = sp.factor(sp.diff(P_def, s) / sp.diff(rho_def, s))
D_def = k0**2 - 3 * k0 * k2_r * s**2 + k1 * k2_r * s**3
assert sp.simplify(cs2_def - (-k2_r * s**2 * fk_def / D_def)) == 0

# EXACT CAUSALITY IDENTITY: c_s^2(s) - 1 == -(k0 - k2_r * s^2)^2 / D(s) !!
cs2_minus_1 = sp.factor(cs2_def - 1)
assert sp.simplify(cs2_minus_1 - (-(k0 - k2_r * s**2)**2 / D_def)) == 0
assert sp.simplify(sp.series(cs2_def, k2_r, 0, 2).removeO() - (-k2_r * s**2 * (k0 - k1 * s) / k0**2)) == 0

# Verify explicit superluminal counterexample (k0=k1=1, s=1/2, k2=3):
cex = {k0: 1, k1: 1, s: sp.Rational(1, 2), k2_r: 3}
fk_cex = sp.simplify(fk_def.subs(cex))
X_cex = sp.simplify(X_def.subs(cex))
D_cex = sp.simplify(D_def.subs(cex))
cs2_cex = sp.simplify(cs2_def.subs(cex))
assert fk_cex == sp.Rational(5, 4) and X_cex == 4 * mu0 and D_cex == -sp.Rational(7, 8) and cs2_cex == sp.Rational(15, 14)

print("  [PASS] Non-silent TDiff f_k(s) = k0 - k1*s + k2*s^2 sound speed on the stated domain:")
print(f"         c_s^2(s)     = {cs2_def}")
print(f"         c_s^2(s) - 1 = {cs2_minus_1}   [EXACT IDENTITY!]")
print(f"         Counterexample (k0=k1=1, s=1/2, k2=3): f_k = {fk_cex}, X = {X_cex}, D = {D_cex} < 0 => c_s^2 = {cs2_cex} > 1 (SUPERLUMINAL!)")
print("         --> Positivity (c_s^2 > 0) ALONE allows k2 > 0 when D < 0, which is STRICTLY superluminal (c_s^2 > 1)!")
print("         Here 0 < c_s^2 <= 1 with f_k > 0 and X > 0 requires D > 0 and k2 < 0.")


# ------------------------------------------------------------------------------
# THEOREM M13-3: EXACT RELATIVISTIC BONDI STRUCTURE, SELF-GRAVITY & OBSERVABLES
# ------------------------------------------------------------------------------
banner("THEOREM M13-3: EXACT RELATIVISTIC BONDI STRUCTURE & PHYSICAL MACH CHECK")
eps_s, einf_s, y_s, cs2_sym = sp.symbols("eps einf y cs2", positive=True)
cs2_eps = eps_s / (2 + 3 * eps_s)
yc_expr = (1 + 3 * cs2_sym) / (2 * cs2_sym)
fc_expr = 1 - 2 / yc_expr
vc2_expr = sp.simplify(cs2_sym * fc_expr / (1 - cs2_sym))
assert sp.simplify(fc_expr + vc2_expr - 1 / (1 + 3 * cs2_sym)) == 0
# Exact static-observer physical 3-velocity v_phys = |u^r| / sqrt(f + (u^r)^2):
vphys_c_sq = sp.simplify(vc2_expr / (fc_expr + vc2_expr))
assert sp.simplify(vphys_c_sq - cs2_sym) == 0

bern_c = sp.simplify((1 + eps_s) / (1 + 3 * cs2_eps) - (1 + einf_s))
# The second root is negative for positive b=eps_inf, by the product of roots.
sol_ec = (1 + 6*einf_s + sp.sqrt((1 + 6*einf_s)**2 + 24*einf_s)) / 6
assert sp.simplify(bern_c.subs(eps_s, sol_ec)) == 0
ec_lim = sp.limit(sol_ec, einf_s, 0)
cs2_lim = sp.simplify(cs2_eps.subs(eps_s, ec_lim))
yc_lim = sp.simplify(yc_expr.subs(cs2_sym, cs2_lim))
vc_lim = sp.sqrt(sp.simplify(vc2_expr.subs(cs2_sym, cs2_lim)))
Phi_lim = sp.simplify(yc_lim**2 * ec_lim * sp.sqrt(1 + ec_lim) * vc_lim)
assert ec_lim == sp.Rational(1, 3) and cs2_lim == sp.Rational(1, 9) and yc_lim == 6 and Phi_lim == 4
print(f"  [PASS] As eps_inf -> 0+, eps_c -> {ec_lim}, r_c/r_g -> {yc_lim},")
print(f"         |u^r_c| -> {vc_lim} c, v_phys,c = c_s,c -> {sp.sqrt(cs2_lim)} c, Phi_crit -> {Phi_lim}.")

# For y>2, the maximum flux on a shell is attained at eps=2A/(3f).
# Its unique exterior minimum selects the smooth transonic inflow when
# homogeneous infinity AND a regular future horizon are imposed.
A_shell = einf_s + 2/y_s
f_shell = 1 - 2/y_s
flux_sq = y_s**4 * eps_s**2 * (A_shell - f_shell * eps_s)
peak = 2*A_shell/(3*f_shell)
assert sp.simplify(sp.diff(flux_sq, eps_s).subs(eps_s, peak)) == 0
envelope = sp.factor(flux_sq.subs(eps_s, peak))
poly = 2*einf_s*y_s**2 + (1 - 6*einf_s)*y_s - 6
assert sp.simplify(sp.diff(envelope, y_s)
                   - 8*y_s**2*(einf_s*y_s + 2)**2*poly/(27*(y_s - 2)**3)) == 0
yc_finite = 12 / (1 - 6*einf_s + sp.sqrt((1 - 6*einf_s)**2 + 48*einf_s))
assert sp.simplify(poly.subs(y_s, yc_finite)) == 0
assert sp.diff(yc_finite, einf_s).subs(einf_s, 0) == -36
# At the minimum d(envelope)/dy vanishes, leaving only the explicit derivative.
assert sp.diff(envelope, einf_s).subs({y_s: 6, einf_s: 0}) / (2*Phi_lim) == 18
flux = sp.Symbol("Phi", positive=True)
eps_horizon = flux / (4 * sp.sqrt(1 + einf_s))
assert sp.simplify(flux_sq.subs({y_s: 2, eps_s: eps_horizon}) - flux**2) == 0
eps_low = flux / (y_s**2 * sp.sqrt(einf_s))
assert sp.simplify(sp.limit(flux_sq.subs(eps_s, eps_low), y_s, sp.oo) - flux**2) == 0
# The larger subcritical root is squeezed between peak and A/f.
assert sp.limit(peak, y_s, 2, dir="+") == sp.oo
assert sp.limit(A_shell/f_shell, y_s, sp.oo) == einf_s
# At exactly zero background the smaller root drops as y^(-3/2).
cold_cubic = flux_sq.subs(einf_s, 0)
tail = flux / (sp.sqrt(2)*y_s**sp.Rational(3, 2))
assert sp.limit(cold_cubic.subs(eps_s, tail), y_s, sp.oo) == flux**2
v2_tail = (flux / (y_s**2 * tail))**2 / (1 + tail)
assert sp.limit(y_s * v2_tail, y_s, sp.oo) == 2
assert sp.limit(tail / peak.subs(einf_s, 0), y_s, sp.oo) == 0
for y_test in (2.01, 3., 6., 100., 1e6):
    # Evaluate the two positive roots in z=f epsilon/A, for Phi=2.
    z_test = np.roots([-1., 1., 0., -(1 - 2/y_test)**2 / (2*y_test)])
    assert np.isrealobj(z_test)
    lo, hi = sorted(u for u in z_test if u > 0)
    assert lo < 2/3 < hi
    if y_test == 1e6:
        eps_test = lo * 2/(y_test - 2)
        assert abs(eps_test * y_test**1.5 / np.sqrt(2.) - 1) < 0.001
print("  [PASS] Finite background: y_c = 6 - 36 b + O(b²), Phi_crit = 4 + 18 b + O(b²).")

# EXACT ANALYTIC CONTROL SOLUTION AT eps_inf = 0, Phi = 4: eps = 2/y, |u^r| = 2/sqrt(y(y+2))!
eps_ctrl = 2 / y_s
ur_ctrl = 2 / sp.sqrt(y_s * (y_s + 2))
f_y_sym = 1 - 2 / y_s
# Verify BOTH exact Bernoulli & exact flux equations identically!
assert sp.simplify((1 + eps_ctrl) * (f_y_sym + ur_ctrl**2) - 1) == 0
assert sp.simplify(y_s**2 * eps_ctrl * sp.sqrt(1 + eps_ctrl) * ur_ctrl - 4) == 0

# Compare fluid variables, not the microscopic actions. Natural units.
# Feng et al. (2112.05160) Eqs. 2.5, 2.9, 2.10 and cold limit 2.21.
rho_star, rg = sp.symbols("rho_star rg", positive=True)
rho_B = rho_star / 4
pressure = rho_star * eps_s**2 / 4
energy = rho_star * eps_s * (1 + 3*eps_s/4)
assert sp.simplify(energy - 3*pressure - 4*sp.sqrt(rho_B*pressure)) == 0
rest = rho_star * eps_s * sp.sqrt(1 + eps_s)
assert sp.simplify(sp.diff(energy, eps_s)*rest - (energy + pressure)*sp.diff(rest, eps_s)) == 0
assert sp.simplify(sp.diff(pressure, eps_s)/sp.diff(energy, eps_s) - cs2_eps) == 0
cold_rate = 4*sp.pi*rg**2 * rho_star * Phi_lim
assert sp.simplify(cold_rate - 64*sp.pi*rg**2*rho_B) == 0

# Brax et al. (1909.02614), Eqs. 14-16, 62, 83-86, 91, 108.
# Match weak-field enthalpy. Their critical numbers are approximate
# results for an oscillatory field. The two strong-field theories differ.
rho_a, rs = 2*rho_star, 2*rg
assert sp.simplify(sp.limit(pressure / energy**2, eps_s, 0) - 1/(2*rho_a)) == 0
flux_unit = rs**2 * 3*rho_a/4  # magnitude per solid angle, neglect far potential
flux_ratio = sp.simplify(cold_rate / (4*sp.pi*flux_unit))
assert flux_ratio == sp.Rational(2, 3)
x_iso = 2.43
y_areal = 2*x_iso*(1 + 1/(4*x_iso))**2
assert 5.90 < y_areal < 5.92 and y_areal < float(yc_lim)
# In Eddington time the b=0 critical phase is proportional to that
# time, so its spatial covector vanishes and -T^t_t equals its rest energy.
u_cov = sp.Matrix([-1/sp.sqrt(1 + eps_ctrl), 0])
edd = sp.Matrix([[-f_y_sym, 2/y_s], [2/y_s, 1 + 2/y_s]])
u_contra = edd.inv()*u_cov
assert sp.simplify(u_contra[1] + ur_ctrl) == 0
assert sp.simplify(u_cov.dot(u_contra) + 1) == 0
T_time = ((energy + pressure) * u_contra[0]*u_cov[0] + pressure).subs(eps_s, eps_ctrl)
horizon_ratio = sp.simplify(-T_time.subs(y_s, 2)/rho_a)
assert horizon_ratio == sp.Rational(7, 8)
print(f"  [PASS] Fluid normalization and cold limit. Comparison: y={y_areal:.5f}, "
      f"RefG flux ratio={flux_ratio}, horizon density ratio={horizon_ratio}.")
print("  [PASS] Exact analytic control solution (eps_inf=0, Phi=4): eps = 2/y, |u^r| = 2/sqrt(y(y+2)):")
for y_ctrl in [5, 6]:
    ep_c = 2.0 / y_ctrl
    ur_c = 2.0 / np.sqrt(y_ctrl * (y_ctrl + 2.0))
    f_c = 1.0 - 2.0 / y_ctrl
    vphys_c = ur_c / np.sqrt(f_c + ur_c**2)
    cs_c = np.sqrt(ep_c / (2.0 + 3.0 * ep_c))
    print(f"         y = {y_ctrl} r_g: |u^r| = {ur_c:.4f} c, v_phys = {vphys_c:.4f} c, c_s = {cs_c:.4f} c -> "
          f"{'SUPERSONIC (v_phys > c_s)' if vphys_c > cs_c + 1e-12 else 'SONIC (v_phys == c_s)'}")
    if y_ctrl == 5:
        assert ur_c < cs_c < vphys_c and abs(vphys_c - 0.4) < 1e-12
    else:
        assert abs(vphys_c - cs_c) < 1e-12 and abs(vphys_c - 1.0 / 3.0) < 1e-12

# Numerical audit at M_sub,0 = 200 eV (RefG v6 illustrative transfer benchmark):
M_200 = 200.0
M4_200 = (M_200**4) * eV4_to_kgm3
eps_inf_200 = rho_sub0 / M4_200
eps_mw_200 = rho_sub_MW / M4_200
cs_inf_200_ms = np.sqrt(eps_inf_200 / 2.0) * c_SI
cs_mw_200_ms = np.sqrt(eps_mw_200 / 2.0) * c_SI
assert abs(cs_mw_200_ms - 8.047) < 0.02
print(f"  [PASS] At M_sub,0 = 200 eV: M^4 = {M4_200:.3e} kg/m^3, c_(s,0) = {cs_inf_200_ms*100:.2f} cm/s, c_(s,MW) = {cs_mw_200_ms:.2f} m/s!")

# The positive zero-flux root is static and singular at the horizon.
eps_static = sp.cancel(A_shell/f_shell)
assert sp.simplify(flux_sq.subs(eps_s, eps_static)) == 0
assert sp.limit(eps_static, y_s, 2, dir="+") == sp.oo
assert sp.limit(eps_static, y_s, sp.oo) == einf_s
assert eps_static.subs({y_s: 6, einf_s: 0}) == sp.Rational(1, 2)
assert eps_ctrl.subs(y_s, 6) == sp.Rational(1, 3)
print("  [PASS] Static hydrostatic (Phi=0: eps=2/(y-2) -> 0.5 at 6 r_g, oo at 2 r_g) strictly separated from")
print("         transonic accretion (Phi=4: eps=2/y -> 1/3 at 6 r_g, 1 at 2 r_g); coupled ODE applies to static Phi=0 only.")

# A/r is the leading static test-fluid profile. The exact linear solution
# for C2=0 includes an additional cosine factor. Table 7 uses the same
# precession measurements to derive the density limits.
r_g_sun = G_SI * M_sun / c_SI**2
A_hyd_200 = M4_200 * 2.0 * r_g_sun
rho_earth_b2 = A_hyd_200 / AU_m
rho_mars_b2 = A_hyd_200 / (1.52366231 * AU_m)
rho_sat_b2 = A_hyd_200 / (9.53707032 * AU_m)
a_mars = 1.52366231 * AU_m
R_sat = 9.53707032 * AU_m
e_mars = 0.09341233
n_mars = 2.0 * np.pi / (1.8808476 * yr_s)
dvarpi_mars = -(2.0 * np.pi * G_SI * A_hyd_200 * np.sqrt(1.0 - e_mars**2)) / (n_mars * a_mars) * (yr_s / arcsec_rad)
R_sg_200_pc = np.sqrt(c_SI**2 / (4.0 * np.pi * G_SI * M4_200)) / pc_m
k_eff_200 = np.sqrt(8.0 * np.pi * G_SI * (1.0 + 2.0 * (-0.05)**2) * M4_200 / c_SI**2)
assert abs(rho_earth_b2 / rho_ephem_earth - 52.35) < 0.1
assert abs(rho_mars_b2 / rho_ephem_mars - 343.56) < 0.2
assert abs(rho_sat_b2 / rho_ephem_sat - 69.86) < 0.2
assert abs(abs(dvarpi_mars) / sig_pi_mars - 333.7) < 0.1
assert abs(R_sg_200_pc - 0.5506) < 0.001
print("  [PASS] Static A/r reference at 200 eV, ratios to Pitjev & Pitjeva Table 7.")
print(f"         Earth {rho_earth_b2/rho_ephem_earth:.2f}, Mars {rho_mars_b2/rho_ephem_mars:.2f}, "
      f"Saturn {rho_sat_b2/rho_ephem_sat:.2f}. Static R_sg = {R_sg_200_pc:.4f} pc.")


def mars_minimum(outer_radius, order, scale=200.0):
    """First-order precession from the density kernel, independent of M(<r)."""
    weight = (scale / M_200)**4
    k_eff = k_eff_200 * np.sqrt(weight)
    assert a_mars*(1 + e_mars) <= outer_radius < np.pi/k_eff
    nodes, weights = np.polynomial.legendre.leggauss(order)
    # The two halves of the orbit contribute equally, integrate f in [0, pi].
    angle = (nodes + 1) * (np.pi/2)
    radial = a_mars*(1 - e_mars**2)/(1 + e_mars*np.cos(angle))
    shape = np.sin(k_eff*(outer_radius - radial))/np.sin(k_eff*outer_radius)
    # Concavity of sin on [0,pi] supplies a separate analytic lower bound.
    assert np.all(shape >= 1 - radial/outer_radius - 1e-14)
    orbit_integral = np.pi * np.dot(weights, radial**3 * shape * np.sin(angle)**2)
    rate = 2*G_SI*A_hyd_200*weight*orbit_integral/(n_mars*a_mars**4*(1 - e_mars**2))
    precession_ratio = rate*yr_s/(arcsec_rad*sig_pi_mars)
    floor = weight*abs(dvarpi_mars)*(1 - a_mars/outer_radius)/sig_pi_mars
    assert precession_ratio >= floor * (1 - 2e-14)
    factor = np.sin(k_eff*(outer_radius - a_mars))/np.sin(k_eff*outer_radius)
    return np.array([rho_mars_b2*weight*factor/rho_ephem_mars, precession_ratio])


for label, radius, expected in (
    ("Saturn semimajor axis", R_sat, [288.67090645, 280.42621705]),
    ("Mars aphelion", a_mars*(1 + e_mars), [29.35087026, 28.51258415]),
):
    minimum = mars_minimum(radius, 64)
    np.testing.assert_allclose(minimum, mars_minimum(radius, 32), rtol=1e-12, atol=0)
    np.testing.assert_allclose(minimum, expected, rtol=0, atol=1e-7)
    print(f"  [PASS] Nonnegative static envelope to {label} ({radius/AU_m:.6f} AU).")
    print(f"         Mars minima: {minimum[0]:.2f} times density limit, "
          f"{minimum[1]:.2f} times precession uncertainty (rounded).")

for radius, at_8p5, at_one in (
    (R_sat, 9.1490148663e-4, 48.873714),
    (a_mars*(1 + e_mars), 9.3023419568e-5, 86.550753),
):
    for scale, expected_rate in ((8.5, at_8p5), (at_one, 1.0)):
        result = mars_minimum(radius, 64, scale)
        np.testing.assert_allclose(result, mars_minimum(radius, 32, scale), rtol=1e-12, atol=0)
        np.testing.assert_allclose(result[1], expected_rate, rtol=5e-8, atol=0)
assert abs(M_200*(sig_pi_mars / abs(dvarpi_mars))**.25 - 46.792463) < 1e-6

# A black hole can absorb a flux. The following mass rate is the b -> 0
# limit of the transonic test-flow benchmark, with no self-gravity.
for name, M_msun in [("10 M_sun BH", 10.0), ("Sgr A* (4.3e6 M_sun)", 4.3e6), ("M87* (6.5e9 M_sun)", 6.5e9)]:
    M_kg = M_msun * M_sun
    r_g = G_SI * M_kg / c_SI**2
    Mdot_b2 = 16.0 * np.pi * r_g**2 * c_SI * M4_200
    t_b2_yr = (M_kg / Mdot_b2) / yr_s
    print(f"         {name:22s}: Frolov transonic Bondi time M/Mdot = {t_b2_yr:.3e} yr (test-fluid)")

# Compare two externally supplied mass rates at a common density and speed.
# Adopt b=eps_MW as the Bernoulli parameter for the local spherical example.
# The conversion from the shift flux to energy flux includes sqrt(1+b).
M_sgra = 4.3e6 * M_sun
r_g_sgra = G_SI * M_sgra / c_SI**2
v_inf_sgra = 100e3
r_capt_sgra = 2 * G_SI*M_sgra / v_inf_sgra**2
Mdot_HL_sgra = np.pi*r_capt_sgra**2 * rho_sub_MW*v_inf_sgra
Mdot_sph_sgra = 4*Mdot_HL_sgra
# Independent cold-limit check of the switch in criticality. The
# finite-background calculation including the mass-rate factor is in test2.
rho_8p5 = 8.5**4 * eV4_to_kgm3
critical_8p5 = 16*np.pi*r_g_sgra**2*c_SI*rho_8p5
freefall_1pc = 4*np.pi*pc_m**2*rho_sub_MW*np.sqrt(2*G_SI*M_sgra/pc_m)
supplies = np.array([Mdot_HL_sgra, Mdot_sph_sgra, freefall_1pc])
np.testing.assert_allclose(supplies/critical_8p5, [2.97445278, 11.8978111, 1.67246894],
                           rtol=1e-8, atol=0)
ages = (M_sgra/critical_8p5/yr_s) * 4.3e6 / np.array([4.3e6, 1e9, 6.5e9])
np.testing.assert_allclose(ages, [3.6821719e11, 1.5833339e9, 2.4358983e8],
                           rtol=1e-7, atol=0)
assert np.all(supplies > critical_8p5) and np.all(supplies < critical_8p5*(200/8.5)**4)
energy_factor = np.sqrt(1 + eps_mw_200)
Phi_HL_sgra = Mdot_HL_sgra / (4*np.pi*r_g_sgra**2*c_SI*M4_200*energy_factor)
E_hor_sgra = hbar_SI * c_SI / (2.0 * r_g_sgra * eV_J)
print(f"  [INFO] Sgr A* interior test flow, r_capt={r_capt_sgra/pc_m:.2f} pc, "
      f"Phi_HL={Phi_HL_sgra:.3e}. Global supply and matching remain OPEN.")
for y_pt in [1e6, 1e3, 6.0, 2.0, 1.0]:
    c3 = -(1.0 - 2.0 / y_pt) * y_pt**4
    c2 = (eps_mw_200 + 2.0 / y_pt) * y_pt**4
    c0 = -(Phi_HL_sgra**2)
    if abs(c3) < 1e-30:
        ep_val = np.sqrt(-c0 / c2)
    else:
        rts = np.roots([c3, c2, 0.0, c0])
        ep_val = min(rt.real for rt in rts if abs(rt.imag) < 1e-12 and rt.real > 0)
    cs_val = np.sqrt(ep_val / (2.0 + 3.0 * ep_val))
    # Evaluate the radial speed using the current to avoid f ~ 1 cancellation.
    ur_val = Phi_HL_sgra / (y_pt**2 * ep_val * np.sqrt(1 + ep_val))
    assert np.isclose((1 + ep_val)*(1 - 2/y_pt + ur_val**2), 1 + eps_mw_200,
                      rtol=2e-12, atol=0)
    Lam3_val = M_200 * ep_val**(7/8) / ((1 + ep_val)**0.25 * (2 + 3*ep_val)**0.125)
    f_pt = 1.0 - 2.0 / y_pt
    if y_pt > 2.0:
        vphys_val = ur_val / np.sqrt(f_pt + ur_val**2)
        assert vphys_val > cs_val and ep_val < 1e-2
        vel_str = f"v_phys/c = {vphys_val:.4f} > c_s/c = {cs_val:.2e}"
    else:
        # Outgoing sound tangent u^mu + c_s n^mu, with n^r = sqrt(f + (u^r)^2).
        # Static observers do not exist here. Test the radial characteristic.
        outward_dr = -ur_val + cs_val * np.sqrt((1 + eps_mw_200)/(1 + ep_val))
        assert outward_dr < 0 and 0 < cs_val < 1
        if y_pt == 2:
            assert np.isclose(ep_val, Phi_HL_sgra/(4*energy_factor), rtol=1e-13, atol=0)
            horizon_cutoff = Lam3_val
        vel_str = f"outgoing acoustic tangent dr = {outward_dr:.4f} (trapped)"
    print(f"         y = {y_pt:9.1f} | eps = {ep_val:.3e} | {vel_str:44s} | Lambda_3 = {Lam3_val:.2e} eV")
t_HL_sgra_yr = M_sgra / Mdot_HL_sgra / yr_s
t_sph_sgra_yr = M_sgra / Mdot_sph_sgra / yr_s
assert abs(t_HL_sgra_yr / 1e9 - 123.79) < 0.01 and abs(t_sph_sgra_yr / 1e9 - 30.95) < 0.01
assert np.isclose(horizon_cutoff, 7.5334e-3, rtol=1e-4)
print(f"         Horizon scale {E_hor_sgra:.2e} eV, local operator scale {horizon_cutoff:.2e} eV.")
print(f"         Supply timescales: Hoyle-Lyttleton {t_HL_sgra_yr/1e9:.2f} Gyr, "
      f"spherical {t_sph_sgra_yr/1e9:.2f} Gyr.")


# ------------------------------------------------------------------------------
# THEOREM M13-4: LANE-EMDEN n = 1 HYDROSTATIC CORE RADIUS (+ COUPLED phi SHIFT)
# ------------------------------------------------------------------------------
banner("THEOREM M13-4: LANE-EMDEN n = 1 HYDROSTATIC CORE RADIUS (v6 LINE 375 + phi)")
r_le, k_le, rho_c_s = sp.symbols("r k_le rho_c", positive=True)
rho_le = rho_c_s * sp.sin(k_le * r_le) / (k_le * r_le)
assert sp.simplify(sp.diff(r_le**2 * sp.diff(rho_le, r_le), r_le) / r_le**2 + k_le**2 * rho_le) == 0

alpha_q = -0.05
g_boost = np.sqrt(1.0 + 2.0 * alpha_q**2)
R_h_200_pc = np.sqrt(np.pi * c_SI**2 / (8.0 * G_SI * M4_200)) / pc_m
R_h_200_eff_pc = R_h_200_pc / g_boost
M4_8p5 = (8.5**4) * eV4_to_kgm3
R_h_8p5_kpc = np.sqrt(np.pi * c_SI**2 / (8.0 * G_SI * M4_8p5)) / kpc_m
R_h_8p5_eff_kpc = R_h_8p5_kpc / g_boost
M_10kpc_eV = ((np.pi * c_SI**2 / (8.0 * G_SI * (10.0 * kpc_m)**2)) / eV4_to_kgm3)**0.25
M_10kpc_eff_eV = M_10kpc_eV / np.sqrt(g_boost)
np.testing.assert_allclose(
    [R_h_200_pc, R_h_200_eff_pc, R_h_8p5_kpc, R_h_8p5_eff_kpc, M_10kpc_eV, M_10kpc_eff_eV],
    [1.223, 1.220, 0.677, 0.675, 2.212, 2.209], rtol=0, atol=0.0005)
print("  [PASS] Newtonian n=1 polytrope, first zero with fixed and responding modulus.")
print(f"         200 eV: {R_h_200_pc:.3f} and {R_h_200_eff_pc:.3f} pc.")
print(f"         8.5 eV: {R_h_8p5_kpc:.3f} and {R_h_8p5_eff_kpc:.3f} kpc.")
print(f"         10 kpc: {M_10kpc_eV:.3f} and {M_10kpc_eff_eV:.3f} eV.")


# ------------------------------------------------------------------------------
# THEOREM M13-5: EXACT RefG v6 MODULUS EOM SIGN & QUASI-STATIC BACKREACTION
# ------------------------------------------------------------------------------
banner("THEOREM M13-5: RefG v6 PRESSURE MODULUS phi(r) SIGN & COUPLED BACKREACTION")
# Exact sign derived from v6/manuscript.tex lines 99-104 (verified symbolically in test3):
#   Box phi - m_q^2 phi = +(alpha_q / M_Pl) * (rho_sub - 3 P_sub) = +(alpha_q / M_Pl) * M^4 * eps
#   Quasi-static limit (Box -> +nabla^2): nabla^2 delta_phi = +(alpha_q/M_Pl) rho_sub
#   Compared to nabla^2 Phi_N = +(1/(2 M_Pl^2)) rho_sub => delta_phi / M_Pl = +2 alpha_q Phi_{N,sub} (Phi_N < 0!)
X_m, X00_m, P2_m, aq_m, Mpl_m, phi_m, eps_m, M4_m = sp.symbols("X X00 P2 aq Mpl phi eps M4", real=True)
X0_m = X00_m * sp.exp(2 * aq_m * phi_m / Mpl_m)
rhs_phi_m = sp.simplify(-sp.diff(sp.Rational(1, 2) * P2_m * (X_m - X0_m)**2, phi_m)
                        .subs(X_m, X0_m * (1 + eps_m)).subs(P2_m, M4_m / (2 * X0_m**2)))
assert sp.simplify(rhs_phi_m - (aq_m / Mpl_m) * M4_m * eps_m) == 0

Phi_MW_neg = -((220e3 / c_SI)**2)
dphi_MW = +2.0 * alpha_q * Phi_MW_neg
assert abs(dphi_MW - 5.385e-8) < 1e-9
print("  [PASS] Exact EOM sign verified: Box phi - m_q^2 phi = +(alpha_q/M_Pl)(rho_sub - 3 P_sub) = +(alpha_q/M_Pl) M^4 eps.")
print(f"  [INFO] Illustrative substrate potential -(220 km/s / c)^2 gives delta(phi)/M_Pl={dphi_MW:+.3e}.")
print(f"         Quasi-static substrate self-attraction G_eff/G={1 + 2*alpha_q**2:.4f}.")
print("         See test3 for the finite free-fall interval and Cassini estimate.")
print("\nVerification checks passed within the stated approximations. Global matching remains OPEN.")
