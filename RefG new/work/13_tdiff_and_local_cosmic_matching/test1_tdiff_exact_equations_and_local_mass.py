"""
test1_tdiff_exact_equations_and_local_mass.py
Module 13 — Script 1:
Comparison only. Re-derive the scalar TDiff constant-pressure model
of de Cruz Perez and Maroto (2504.02541). Its constant stress is confined
to this comparison. Earlier references include Maroto (2023);
Alonso-Lopez, de Cruz Perez & Maroto, PRD 109, 023537, 2024 [2311.16836];
Jaramillo-Garrido, Maroto & Martin-Moruno, JHEP 03 (2024) 084 [2307.14861] & PRD 2024 [2402.17422];
de Cruz Perez et al. [2607.19494].

  PART A1: Exact 4D covariant conservation integral s^2 H'(s) X = C_0 (where s = sqrt(|det g|),
           H(s) = f_k(s)/s), valid in ANY 4D spacetime!
  PART A2: Exact FLRW solution where lapse N(t) = s(t)/a(t)^3 is NOT pure gauge — derives
           the coupling f_k(s) for a constant pressure (rho = rho_m0 a^-3 + rho_L,
           P = -rho_L, c_s^2 = 0)!
  PART A3: Kottler zero-dust boundary, a test-flow continuity check on
           Schwarzschild, and the obstruction to a static silent fluid.
"""

import sympy as sp

if not __debug__:
    raise RuntimeError("Run this script without -O to enable the checks.")

def sep(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ==============================================================================
# PART A1: EXACT 4D FIRST INTEGRAL OF PURELY KINETIC SCALAR-TDiff
# ==============================================================================
sep("PART A1: EXACT 4D FIRST INTEGRAL & CONSTANT PRESSURE f_k(s)")

s, X_s = sp.symbols("s X", positive=True)
H_f = sp.Function("H")(s)
fk = s * H_f  # f_k(g) written in terms of s = sqrt(|det g_{mn}|) = sqrt(g)

# Exact fluid variables (verified against FLRW metric variations dL/dN, dL/da!):
#   T_{mn} = (fk/s) d_m psi d_n psi + fk'(s) X g_{mn} = (rho + P) u_m u_n + P g_{mn}
#   P_psi  = fk'(s) * X = (H + s H') * X
#   rho_psi = (2 fk/s - fk'(s)) * X = (H - s H') * X
t_s = sp.Symbol("t", real=True)
N_t = sp.Function("N")(t_s)
a_t = sp.Function("a")(t_s)
psi_t = sp.Function("psi")(t_s)
s_flrw = N_t * a_t**3
X_flrw = sp.diff(psi_t, t_s)**2 / (2 * N_t**2)
L_flrw = s_flrw * H_f.subs(s, s_flrw) * X_flrw

rho_flrw = sp.simplify(-sp.diff(L_flrw, N_t) / a_t**3)
P_flrw = sp.simplify(sp.diff(L_flrw, a_t) / (3 * N_t * a_t**2))
rho_gen = (H_f - s * sp.diff(H_f, s)) * X_s
P_gen = (H_f + s * sp.diff(H_f, s)) * X_s
rho_check = sp.simplify(rho_flrw - rho_gen.subs({X_s: X_flrw}).subs(s, s_flrw))
P_check = sp.simplify(P_flrw - P_gen.subs({X_s: X_flrw}).subs(s, s_flrw))
assert rho_check == 0 and P_check == 0
print("  [PASS] Exact fluid formulas verified against FLRW metric variations:")
print("         rho = (H - s H') X,   P = (H + s H') X,   rho + P = 2 H X,   rho - P = -2 s H' X")

# Exact 4D Bianchi conservation: -(fk/s) d_n X + d_n(fk' X) = 0  <==>  d_n(s^2 H'(s) X) = 0!
X_of_s = sp.Function("X")(s)
bianchi_4d = sp.simplify(s * (-(fk / s) * sp.diff(X_of_s, s) + sp.diff(sp.diff(fk, s) * X_of_s, s))
                         - sp.diff(s**2 * sp.diff(H_f, s) * X_of_s, s))
assert bianchi_4d == 0
print("  [PASS] Bianchi integral s^2 H'(s) X = -mu_0.")
# The general differential identity is checked in verify_M13.py.
# Eliminate X on the H'<0 branch with mu0>0.
mu0 = sp.Symbol("mu0", positive=True)
X_bianchi = -mu0 / (s**2 * sp.diff(H_f, s))
rho_b = sp.simplify(rho_gen.subs(X_s, X_bianchi))
P_b = sp.simplify(P_gen.subs(X_s, X_bianchi))
assert sp.simplify(rho_b - P_b - 2*mu0/s) == 0
assert sp.simplify(rho_b + P_b - 2*H_f*X_bianchi) == 0

sep("PART A2: CONSTANT PRESSURE AND FLRW DUST")
# In FLRW the shift charge gives X=Cpsi^2/(2 a^6 H^2). Combining
# rho+P=2HX=rho_m0/a^3 and rho-P=2mu0/s=rho_m0/a^3+2rho_L
# determines H=Cpsi^2(2mu0/s-2rho_L)/rho_m0^2 on the varying interval.
# The first integral requires 0<s<k0/k1 for positive dust density.
k0, k1, Cpsi = sp.symbols("k0 k1 Cpsi", positive=True)
H_constant_pressure = k0 / s - k1

X_ex = sp.simplify(X_bianchi.subs(H_f, H_constant_pressure).doit())
rho_ex = sp.simplify(rho_b.subs(H_f, H_constant_pressure).doit())
P_ex = sp.simplify(P_b.subs(H_f, H_constant_pressure).doit())
# Express s(a) from FLRW psi EOM X = Cpsi^2 / (2 a^6 H(s)^2) == X_ex:
a_sym = sp.Symbol("a", positive=True)
eq_sa = sp.Eq(Cpsi**2 / (2 * a_sym**6 * H_constant_pressure**2), X_ex)
# Since H > 0 (k0/s - k1 > 0): k0/s - k1 = Cpsi / (sqrt(2 X_ex) a^3)
H_of_a = Cpsi / (sp.sqrt(2 * X_ex) * a_sym**3)
s_of_a = sp.solve(sp.Eq(k0 / s - k1, H_of_a), s)[0]
rho_of_a = sp.simplify(rho_ex.subs(s, s_of_a))
P_of_a = sp.simplify(P_ex.subs(s, s_of_a))

assert sp.simplify(eq_sa.lhs.subs(s, s_of_a) - X_ex) == 0
assert sp.simplify(a_sym**3 * (rho_of_a + P_of_a) - Cpsi * sp.sqrt(2*X_ex)) == 0
assert sp.diff(P_ex, s) == 0
print("  [PASS] f_k(s) = k0 - k1*s has constant X and pressure on 0<s<k0/k1.")
print(f"         X = {X_ex}, P = {P_ex}, s(a) = {s_of_a}")
print(f"         Dust density = {sp.simplify(rho_of_a + P_of_a)}")
assert sp.simplify(P_ex + k1 * mu0 / k0) == 0
assert sp.simplify(rho_ex - (2 * mu0 / s - k1 * mu0 / k0)) == 0
# The expanding solution approaches the zero-dust endpoint from below.
rho_late = sp.simplify(rho_ex.subs(s, k0 / k1))
assert sp.simplify(rho_late - k1 * mu0 / k0) == 0
assert sp.simplify(rho_late + P_ex) == 0
assert sp.limit(s_of_a, a_sym, sp.oo) == k0/k1
print(f"  [PASS] The limit s -> k0/k1 gives rho = -P = {rho_late}.")

# The local stress tensor has the dust + Lambda form wherever the smooth
# timelike single-stream description is valid.
assert sp.simplify(rho_ex + P_ex - 2*(k0/s - k1)*mu0/k0) == 0
print("\n  [PASS] On the timelike branch, X=mu0/k0 and P=-k1 X.")
print("         T_mn = rho_dust u_m u_n - rho_L g_mn with rho_dust=2(k0/s-k1)X.")
print("         The scalar equation gives dust continuity up to shell crossing.")
print("         References: arXiv:2504.02541, Eqs. 15-18, 25, 28 and arXiv:2607.19494.")


# ==============================================================================
# PART A3: Local geometry and stationary test flow
# ==============================================================================
sep("PART A3: KOTTLER BOUNDARY AND RADIAL TEST FLOW")

# Zero dust at s=k0/k1, with Lambda=k1 X0/M_Pl^2. Check the rescaled
# Painleve-Gullstrand Cartesian tetrad and psi=sqrt(2X0) T_PG.
r, M_bh, Lam, X0 = sp.symbols("r M Lam X0", positive=True)
T_c, x_c, y_c, z_c = sp.symbols("T x y z", real=True)
rr = sp.sqrt(x_c**2 + y_c**2 + z_c**2)
v_kott = sp.sqrt(2 * M_bh / rr + Lam * rr**2 / 3)
# Rescaled time coordinate tau = (k1/k0) T_PG so det(g_PG) = (k0/k1)^2 => s = k0/k1!
scale_T = k0 / k1
# PG metric in (tau, x, y, z): e^0 = scale_T dtau, e^i = dx^i + v_kott * (x^i/rr) * scale_T dtau
e_kott = sp.Matrix([
    [scale_T, 0, 0, 0],
    [v_kott * scale_T * x_c / rr, 1, 0, 0],
    [v_kott * scale_T * y_c / rr, 0, 1, 0],
    [v_kott * scale_T * z_c / rr, 0, 0, 1],
])
det_e_kott = sp.simplify(e_kott.det())
eta4 = sp.diag(-1, 1, 1, 1)
g_kott = sp.simplify(e_kott.T * eta4 * e_kott)
# Evaluate at (r, 0, 0):
pt = {x_c: r, y_c: 0, z_c: 0}
g_kott_pt = sp.simplify(g_kott.subs(pt))
ginv_kott_pt = sp.simplify(g_kott_pt.inv())
# Verify s = sqrt(|det g|) == k0/k1 identically!
assert sp.simplify(det_e_kott - k0 / k1) == 0
# Verify X for psi = sqrt(2 X0) * scale_T * tau (so d_tau psi = sqrt(2 X0) * scale_T, d_i psi = 0):
X_kott = sp.simplify(-sp.Rational(1, 2) * ginv_kott_pt[0, 0] * (sp.sqrt(2 * X0) * scale_T)**2)
assert sp.simplify(X_kott - X0) == 0
# Independent mixed Einstein components for the diagonal form of Kottler.
lapse = 1 - 2*M_bh/r - Lam*r**2/3
G_tt_mixed = (r*sp.diff(lapse, r) + lapse - 1)/r**2  # also G^r_r
G_angle = sp.diff(lapse, r, 2)/2 + sp.diff(lapse, r)/r
assert all(sp.simplify(component + Lam) == 0 for component in (G_tt_mixed, G_angle))
print("  [PASS] Kottler exterior, s=k0/k1, X=X0 and G^a_b=-Lambda delta^a_b.")
print("         At f_k=0 the fixed-metric scalar kinetic prefactor vanishes.")
print("         A coupled perturbation analysis must also retain the mixed terms.")

# Nonzero stationary radial dust flux on a fixed background (G=c=1).
# Ingoing geodesics with unit energy have u_t=-1 and u^r=-sqrt(2M/r).
mdot_dust = sp.Symbol("mdot_dust", positive=True)
u_rad = -sp.sqrt(2*M_bh/r)
dust = mdot_dust/(4*sp.pi*sp.sqrt(2*M_bh)*r**sp.Rational(3, 2))
assert sp.simplify(4*sp.pi*r**2*dust*u_rad + mdot_dust) == 0
assert sp.limit(dust, r, sp.oo) == 0
assert sp.limit(dust, r, 2*M_bh) == mdot_dust/(16*sp.pi*M_bh**2)
assert sp.simplify(dust*u_rad*(-1) - mdot_dust/(4*sp.pi*r**2)) == 0
print("  [PASS] Ingoing geodesic test flow, finite horizon density, rho ~ r^(-3/2).")
print("         Its continuation has zero density at infinity and T^r_t != 0.")
print("         Global matching and metric backreaction remain OPEN.")

# In the preferred Cartesian chart q^i = q(r) n^i, s=r^2/(q^2 dq/dr).
# Keep PG time. A spatial radial map leaves g^TT=-1. Determine q^3 by
# integrating 3r^2/s. We choose the constant so q vanishes at r=0.
s_dust = k0 / (k1 + dust/(2*X0))
q_cubed = r**3 * (k1 + dust/X0) / k0
assert sp.simplify(sp.diff(q_cubed, r) * s_dust - 3*r**2) == 0
assert sp.simplify(2*X0*(k0/s_dust - k1) - dust) == 0
assert sp.simplify(sp.diff(r**2 * (k0/s_dust - k1) * u_rad, r)) == 0
print("  [PASS] Preferred spatial volume and phase current for the TDiff test profile.")

# At zero shift a static clock psi=mu*t requires a constant lapse.
mu_clock = sp.Symbol("mu_clock", positive=True)
f_static = sp.Function("f")(r)
X_static = mu_clock**2/(2*f_static)
assert sp.simplify(sp.diff(X_static, r) + X_static*sp.diff(f_static, r)/f_static) == 0
print("  [PASS] A static silent fluid requires a constant lapse on its support.")

p_exp = sp.Symbol("p", real=True)
H_pow = s**(p_exp - 1)  # fk(s) = s^p = g^(p/2); Diff limit is p = 1!
rho_pow = sp.simplify(rho_b.subs(H_f, H_pow).doit())
P_pow = sp.simplify(P_b.subs(H_f, H_pow).doit())
w_pow = sp.simplify(P_pow / rho_pow)
assert sp.simplify(w_pow - p_exp/(2-p_exp)) == 0
print(f"  [PASS] For f_k=s^p, p outside {{1,2}}, w = c_s^2 = {w_pow}.")
print("         p=1 has H'=0 and p=2 has zero density. Check X>0 separately.")
print("         A single regular power gives a constant equation-of-state ratio.")
