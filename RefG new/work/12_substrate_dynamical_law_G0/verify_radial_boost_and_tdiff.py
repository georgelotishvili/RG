"""Module 12 cross-checks using independent coframe calculations.

C1. Infinitesimal radial boosts at fixed zero teleparallel spin connection,
    for A(t,r), B(t,r), the static metric, flat space and homogeneous FLRW.
C2. Linear TDiff invariance, the trace kinetic term and the dust constraint.
C3. Type 8 has no linear Newtonian solution for nonzero static dust.
C4. The Nordtvedt combination vanishes in the regular PPN calculation.
C5. Vary the radial scale independently before imposing the isotropic ansatz.
"""

import sympy as sp

if not __debug__:
    raise RuntimeError("Run this script without -O to enable the checks.")

eta = sp.diag(-1, 1, 1, 1)


def sep(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ==============================================================================
# C1. Apply the boost to the tetrad alone with zero teleparallel spin connection.
# ==============================================================================
sep("C1. CARTESIAN TETRAD UNDER A RADIAL BOOST")

t_s, r_s, th_s, ph_s = sp.symbols("t r th ph", positive=True)
eps = sp.Symbol("eps", real=True)
A_f = sp.Function("A")(t_s, r_s)
B_f = sp.Function("B")(t_s, r_s)
lam = sp.Function("lam")(t_s, r_s)
G_f = sp.Function("G")(t_s, r_s)

# The unrotated spherical tetrad gives inertial torsion even in flat space.
e_bad = sp.diag(1, 1, r_s, r_s * sp.sin(th_s))
e_bad_inv = e_bad.inv()
coords_sph = [t_s, r_s, th_s, ph_s]
T_bad = [[[sp.diff(e_bad[a, n], coords_sph[m]) - sp.diff(e_bad[a, m], coords_sph[n])
           for n in range(4)] for m in range(4)] for a in range(4)]
v_bad_lo = [sp.simplify(sum(e_bad_inv[m, a] * T_bad[a][m][n] for a in range(4) for m in range(4))) for n in range(4)]
g_sph_inv = sp.diag(-1, 1, 1 / r_s**2, 1 / (r_s**2 * sp.sin(th_s)**2))
v2_bad = sp.simplify(sum(g_sph_inv[n, n] * v_bad_lo[n]**2 for n in range(4)))
assert sp.simplify(v2_bad - (4 + sp.cot(th_s)**2) / r_s**2) == 0
print(f"  Unrotated spherical tetrad in flat space, v^2 = {v2_bad}")

# Boost along the radial direction, then rotate spatial components to
# Cartesian axes. Only first variations at zero rapidity enter the test.
ch = 1 + sp.Rational(1, 2) * eps**2 * lam**2
sh = eps * lam
e_r_row = sp.Matrix([[sh * A_f, ch * B_f, 0, 0]])
e_th_row = sp.Matrix([[0, 0, B_f * r_s, 0]])
e_ph_row = sp.Matrix([[0, 0, 0, B_f * r_s * sp.sin(th_s)]])
e0_row = sp.Matrix([[ch * A_f, sh * B_f, 0, 0]])

e_good = sp.Matrix.vstack(
    e0_row,
    sp.sin(th_s) * sp.cos(ph_s) * e_r_row + sp.cos(th_s) * sp.cos(ph_s) * e_th_row - sp.sin(ph_s) * e_ph_row,
    sp.sin(th_s) * sp.sin(ph_s) * e_r_row + sp.cos(th_s) * sp.sin(ph_s) * e_th_row + sp.cos(ph_s) * e_ph_row,
    sp.cos(th_s) * e_r_row - sp.sin(th_s) * e_th_row,
)
# Inverse to the same order in eps.
R4 = sp.Matrix([
    [1, 0, 0, 0],
    [0, sp.sin(th_s) * sp.cos(ph_s), sp.cos(th_s) * sp.cos(ph_s), -sp.sin(ph_s)],
    [0, sp.sin(th_s) * sp.sin(ph_s), sp.cos(th_s) * sp.sin(ph_s), sp.cos(ph_s)],
    [0, sp.cos(th_s), -sp.sin(th_s), 0],
])
e_sph_inv = sp.Matrix([
    [ch / A_f, -sh / A_f, 0, 0],
    [-sh / B_f, ch / B_f, 0, 0],
    [0, 0, 1 / (B_f * r_s), 0],
    [0, 0, 0, 1 / (B_f * r_s * sp.sin(th_s))],
])
e_good_inv = e_sph_inv * R4.T

# The Cartesian tetrad must have zero torsion in the flat unboosted limit.
T_good_flat = [[[sp.simplify((sp.diff(e_good[a, n], coords_sph[m]) - sp.diff(e_good[a, m], coords_sph[n])).subs({eps: 0, A_f: 1, B_f: 1}))
                 for n in range(4)] for m in range(4)] for a in range(4)]
assert all(T_good_flat[a][m][n] == 0 for a in range(4) for m in range(4) for n in range(4))
print("  Cartesian tetrad in spherical coordinates has zero flat-space torsion.")

# Compute the first variation of e * v^mu for general A(t,r), B(t,r), lam(t,r).
e0 = e_good.subs(eps, 0)
e1 = sp.diff(e_good, eps).subs(eps, 0)
ei0 = e_good_inv.subs(eps, 0)
ei1 = sp.diff(e_good_inv, eps).subs(eps, 0)

T0 = [[[sp.diff(e0[a, n], coords_sph[m]) - sp.diff(e0[a, m], coords_sph[n]) for n in range(4)] for m in range(4)] for a in range(4)]
T1 = [[[sp.diff(e1[a, n], coords_sph[m]) - sp.diff(e1[a, m], coords_sph[n]) for n in range(4)] for m in range(4)] for a in range(4)]

v1_lo = [sp.trigsimp(sp.expand(sum(ei0[m, a] * T1[a][m][n] + ei1[m, a] * T0[a][m][n]
                                   for a in range(4) for m in range(4)))) for n in range(4)]
det_e4 = A_f * B_f**3 * r_s**2 * sp.sin(th_s)
g_inv4 = sp.diag(-1 / A_f**2, 1 / B_f**2, 1 / (B_f**2 * r_s**2), 1 / (B_f**2 * r_s**2 * sp.sin(th_s)**2))
eB1_good = sp.trigsimp(sp.expand(2 * sum(sp.diff(det_e4 * g_inv4[n, n] * v1_lo[n], coords_sph[n]) for n in range(4)) / sp.sin(th_s)))
# Here S_B = int e G B_boundary. For the original interaction S_B/2
# both sides of the first-variation identity carry an extra factor 1/2.
# Divide out the common angular factor sin(th) throughout.
LB1_g = G_f * eB1_good
EL_good = sp.factor(sp.cancel(
    sp.diff(LB1_g, lam)
    - sp.diff(sp.diff(LB1_g, sp.diff(lam, t_s)), t_s)
    - sp.diff(sp.diff(LB1_g, sp.diff(lam, r_s)), r_s)
    + sp.diff(sp.diff(LB1_g, sp.diff(lam, t_s, 2)), t_s, 2)
    + sp.diff(sp.diff(LB1_g, sp.diff(lam, t_s, r_s)), t_s, r_s)
    + sp.diff(sp.diff(LB1_g, sp.diff(lam, r_s, 2)), r_s, 2)
))
expected_EL = 2 * r_s**2 * (
    sp.diff(B_f**2, t_s) * sp.diff(G_f, r_s)
    - sp.diff(B_f**2, r_s) * sp.diff(G_f, t_s)
)
assert sp.simplify(EL_good - expected_EL) == 0
static_B = sp.Function("B_static")(r_s)
EL_static = EL_good.subs(B_f, static_B).doit()
assert sp.simplify(EL_static + 2 * r_s**2 * sp.diff(static_B**2, r_s) * sp.diff(G_f, t_s)) == 0
assert EL_good.subs(B_f, 1).doit() == 0

# Both derivatives can be nonzero while the two contributions cancel.
# This is a constraint check only. The remaining field equations are independent.
assert sp.simplify(EL_good.subs(G_f, B_f**2).doit()) == 0
assert EL_good.subs({B_f: 1 + r_s, G_f: t_s}).doit().expand() == -4*r_s**2 - 4*r_s**3
assert EL_good.subs({B_f: 1 + t_s, G_f: r_s}).doit().expand() == 4*r_s**2 + 4*r_s**2*t_s
print(f"  General EL_lam / sin(th) = {EL_good}")
print("  Static metric gives -2 r^2 (B^2)' d_t G. G = B(t,r)^2 cancels the general variation.")

# Check homogeneous FLRW independently with a boost along x.
x_c, y_c, z_c = sp.symbols("x y z", real=True)
a_t = sp.Function("a")(t_s)
lam_flrw = sp.Function("lam_f")(t_s, x_c)
G_flrw = sp.Function("G_f")(t_s)
e_fl = sp.Matrix([
    [1, eps * lam_flrw * a_t, 0, 0],
    [eps * lam_flrw, a_t, 0, 0],
    [0, 0, a_t, 0],
    [0, 0, 0, a_t],
])
ei_fl = sp.Matrix([
    [1, -eps * lam_flrw, 0, 0],
    [-eps * lam_flrw / a_t, 1 / a_t, 0, 0],
    [0, 0, 1 / a_t, 0],
    [0, 0, 0, 1 / a_t],
])
c_fl = [t_s, x_c, y_c, z_c]
e0f = e_fl.subs(eps, 0); e1f = sp.diff(e_fl, eps).subs(eps, 0)
ei0f = ei_fl.subs(eps, 0); ei1f = sp.diff(ei_fl, eps).subs(eps, 0)
T0f = [[[sp.diff(e0f[a, n], c_fl[m]) - sp.diff(e0f[a, m], c_fl[n]) for n in range(4)] for m in range(4)] for a in range(4)]
T1f = [[[sp.diff(e1f[a, n], c_fl[m]) - sp.diff(e1f[a, m], c_fl[n]) for n in range(4)] for m in range(4)] for a in range(4)]
v1f = [sp.expand(sum(ei0f[m, a] * T1f[a][m][n] + ei1f[m, a] * T0f[a][m][n] for a in range(4) for m in range(4))) for n in range(4)]
g_fl_inv = sp.diag(-1, 1 / a_t**2, 1 / a_t**2, 1 / a_t**2)
eB1_fl = sp.simplify(2 * sum(sp.diff(a_t**3 * g_fl_inv[n, n] * v1f[n], c_fl[n]) for n in range(4)))
LB1_fl = G_flrw * eB1_fl
EL_fl = sp.simplify(
    sp.diff(LB1_fl, lam_flrw)
    - sp.diff(sp.diff(LB1_fl, sp.diff(lam_flrw, t_s)), t_s)
    - sp.diff(sp.diff(LB1_fl, sp.diff(lam_flrw, x_c)), x_c)
    + sp.diff(sp.diff(LB1_fl, sp.diff(lam_flrw, t_s, 2)), t_s, 2)
    + sp.diff(sp.diff(LB1_fl, sp.diff(lam_flrw, t_s, x_c)), t_s, x_c)
    + sp.diff(sp.diff(LB1_fl, sp.diff(lam_flrw, x_c, 2)), x_c, 2)
)
assert EL_fl == 0
assert EL_good.subs({B_f: a_t, G_f: G_flrw}).doit() == 0
print("  Homogeneous FLRW with G(t) satisfies the boost equation.")


# ==============================================================================
# C2: FULL 2-PARAMETER LINEAR TDiff PLANE OF NEWER GR & UNIMODULAR / WEYL POINT
# ==============================================================================
sep("C2: FULL 2-PARAMETER LINEAR TDiff PLANE & ALVAREZ ET AL. (2006) CONDITION")

w, k = sp.symbols("w k", real=True)
q1, q2, q3, q4, q5 = sp.symbols("q1 q2 q3 q4 q5", real=True)
# In the nonmetricity calculation Ss denotes the full metric perturbation
# h = delta g, with h_tr = tr(h). The gauge parameter absorbs a factor of two.
s00, s03, s33, str_, h_tr, xi_t = sp.symbols("h00 h03 h33 hT h_tr xi_t", real=True)
qv = [-w, sp.Integer(0), sp.Integer(0), k]

Ss = sp.zeros(4, 4)
Ss[0, 0] = s00; Ss[0, 3] = Ss[3, 0] = s03; Ss[3, 3] = s33
Ss[1, 1] = str_; Ss[2, 2] = str_

Q = [[[qv[a] * Ss[m, n] for n in range(4)] for m in range(4)] for a in range(4)]
Q1v = [sum(eta[m, m] * Q[a][m][m] for m in range(4)) for a in range(4)]
Q2v = [sum(eta[a, a] * Q[a][a][n] for a in range(4)) for n in range(4)]
J1 = sum(eta[a, a] * eta[m, m] * eta[n, n] * Q[a][m][n]**2 for a in range(4) for m in range(4) for n in range(4))
J2 = sum(eta[a, a] * eta[m, m] * eta[n, n] * Q[a][m][n] * Q[m][a][n] for a in range(4) for m in range(4) for n in range(4))
J3 = sum(eta[a, a] * Q1v[a]**2 for a in range(4))
J4 = sum(eta[a, a] * Q2v[a]**2 for a in range(4))
J5 = sum(eta[a, a] * Q1v[a] * Q2v[a] for a in range(4))

L_td_2p = sp.expand((q1 * J1 + q2 * J2 + q3 * J3 + q4 * J4 + q5 * J5).subs({q1: -sp.Rational(1, 4), q2: sp.Rational(1, 2) - q4}))
# Apply the longitudinal scalar part of the linear TDiff transformation.
td_res_2p = sp.expand(L_td_2p.subs({
    s00: s00 - w * k * xi_t,
    s03: s03 + sp.Rational(1, 2) * (w**2 + k**2) * xi_t,
    s33: s33 - w * k * xi_t,
}) - L_td_2p)
print(f"  Linear scalar TDiff shift residual for arbitrary (q3, q5) = {td_res_2p}")
assert td_res_2p == 0

# Eliminate auxiliaries on the linear vacuum plane at generic momentum.
L_td_h = sp.expand(L_td_2p.subs({s03: 0, s00: s33 + 2 * str_ - h_tr}))
sol_2p = sp.solve([sp.diff(L_td_h, s33), sp.diff(L_td_h, str_)], [s33, str_])
L_td_red_2p = sp.factor(sp.expand(L_td_h.subs(sol_2p)))
coeff_td = sp.factor(sp.cancel(L_td_red_2p / ((w**2 - k**2) * h_tr**2)))
boundary_q3 = (12 * q5**2 + 4 * q5 + 1) / 8
assert sp.simplify(coeff_td - (boundary_q3 - q3)) == 0
print(f"  Vacuum trace coefficient = {coeff_td}")
print("  A healthy propagating trace requires this coefficient to be positive.")

# Probe the entire zero-coefficient curve under H2. Here rho_s is the
# coefficient of h00 after dividing out the gravitational prefactor.
rho_s = sp.Symbol("rho_s", positive=True)
L_boundary = L_td_2p.subs({q3: boundary_q3, w: 0, s03: 0}) + s00 * rho_s
eqs = sp.Matrix([sp.diff(L_boundary, field) for field in (s00, s33, str_)])
null = sp.Matrix([-(2*q5 + 1), -(6*q5 + 1), 2*q5 + 1])
assert sp.expand(null.dot(eqs) + (2*q5 + 1)*rho_s) == 0
weyl_q5 = -sp.Rational(1, 4)
assert coeff_td.subs({q5: weyl_q5, q3: sp.Rational(3, 32)}) == 0
assert sp.linsolve(eqs.subs(q5, weyl_q5), [s00, s33, str_]) == sp.EmptySet
assert sp.linsolve(eqs.subs(q5, -sp.Rational(1, 2)), [s00, s33, str_]) == sp.FiniteSet(
    (rho_s / k**2, s33, rho_s / k**2)
)
print("  For k != 0 the boundary requires (2 q5 + 1) rho_s = 0.")
print("  The Weyl point fails the H2 dust test. The STEGR point admits a response.")


# ==============================================================================
# C3 & C4: TYPE 8 (dv = 2/3) & EXACT NORDTVEDT IDENTITY 4*beta - gamma - 3 == 0
# ==============================================================================
sep("C3 & C4: TYPE 8 (dv = 2/3) & HAYASHI-SHIRAFUJI NORDTVEDT IDENTITY")
dv = sp.Symbol("dv", real=True)
gamma_hs = (dv - 1) / (2 * dv - 1)
beta_hs = (7 * dv - 4) / (4 * (2 * dv - 1))
nordtvedt = sp.simplify(4 * beta_hs - gamma_hs - 3)
assert nordtvedt == 0
print("  The regular PPN expressions satisfy 4 beta - gamma - 3 = 0.")

# For da=0, vary the static coframe action before solving for the fields.
# Here s00 and str_ denote the symmetric coframe components, delta g / 2.
dv8 = sp.Rational(2, 3)
assert ((3*dv - 2)/dv).subs(dv, dv8) == 0
L_static = k**2 * (str_**2 - 2*s00*str_ - dv*(s00 - 2*str_)**2/2) + rho_s*s00
eq8 = [sp.diff(L_static, field).subs(dv, dv8) for field in (s00, str_)]
assert sp.expand(eq8[0] - eq8[1]) == rho_s
assert sp.linsolve(eq8, [s00, str_]) == sp.EmptySet
print("  Type 8 requires rho_s = 0. Its sourced PPN gamma is undefined.")


# ==============================================================================
# C5: EXACT 3RD RADIAL CONSTRAINT EOM FOR STATIC SPHERICAL NGR
# ==============================================================================
sep("C5: EXACT 3RD RADIAL CONSTRAINT EOM (B_r(r) != B_th(r) VARIATION)")

# Introduce an independent radial factor exp(wr) and angular factor exp(wb).
# Compute the invariants after differentiating the Cartesian tetrad.
u_f = sp.Function("u")(r_s)
wr_f = sp.Function("wr")(r_s)
wb_f = sp.Function("wb")(r_s)
A_3 = sp.exp(u_f); Nr_3 = sp.exp(wr_f); B_3 = sp.exp(wb_f)

e_r3 = sp.Matrix([[0, Nr_3, 0, 0]])
e_th3 = sp.Matrix([[0, 0, B_3 * r_s, 0]])
e_ph3 = sp.Matrix([[0, 0, 0, B_3 * r_s * sp.sin(th_s)]])
e0_3 = sp.Matrix([[A_3, 0, 0, 0]])
eg3 = sp.Matrix.vstack(
    e0_3,
    sp.sin(th_s) * sp.cos(ph_s) * e_r3 + sp.cos(th_s) * sp.cos(ph_s) * e_th3 - sp.sin(ph_s) * e_ph3,
    sp.sin(th_s) * sp.sin(ph_s) * e_r3 + sp.cos(th_s) * sp.sin(ph_s) * e_th3 + sp.cos(ph_s) * e_ph3,
    sp.cos(th_s) * e_r3 - sp.sin(th_s) * e_th3,
)
eg3_inv = sp.diag(1 / A_3, 1 / Nr_3, 1 / (B_3 * r_s), 1 / (B_3 * r_s * sp.sin(th_s))) * R4.T

# Evaluate on the positive x axis using spherical symmetry.
sub_pt = {th_s: sp.pi / 2, ph_s: 0}
T3_coord = [[[sp.simplify((sp.diff(eg3[a, n], coords_sph[m]) - sp.diff(eg3[a, m], coords_sph[n])).subs(sub_pt))
              for n in range(4)] for m in range(4)] for a in range(4)]
eg3_inv_pt = sp.simplify(eg3_inv.subs(sub_pt))
# Orthonormal torsion T_{a b c} = eta_{a d} e_b^m e_c^n T^d_{m n}:
T3_on = [[[sp.simplify(eta[a, a] * sum(eg3_inv_pt[m, b] * eg3_inv_pt[n, c] * T3_coord[a][m][n]
                                       for m in range(4) for n in range(4)))
           for c in range(4)] for b in range(4)] for a in range(4)]
v3 = [sp.simplify(sum(eta[a, a] * T3_on[a][a][c] for a in range(4))) for c in range(4)]
I1_3 = sp.simplify(sum(eta[a, a] * eta[b, b] * eta[c, c] * T3_on[a][b][c]**2 for a in range(4) for b in range(4) for c in range(4)))
I2_3 = sp.simplify(sum(eta[a, a] * eta[b, b] * eta[c, c] * T3_on[a][b][c] * T3_on[b][a][c] for a in range(4) for b in range(4) for c in range(4)))
I3_3 = sp.simplify(sum(eta[c, c] * v3[c]**2 for c in range(4)))
t2_3 = sp.simplify(sp.Rational(1, 2) * (I1_3 + I2_3 - I3_3))
print(f"  Exact anisotropic radial invariants (e^0=e^u dt, e^r=e^wr dr, e^ang=e^wb r dOmega):")
print(f"    t^2 = {sp.factor(t2_3)}")
print(f"    v^2 = {sp.factor(I3_3)}")

# Reduced radial Lagrangian L_3 = -(1/2) * r^2 * e^{u + wr + 2 wb} * [ (2/3) t^2 + (-2/3 + dv) v^2 ]
L3 = sp.expand(-sp.Rational(1, 2) * r_s**2 * sp.exp(u_f + wr_f + 2 * wb_f) * (sp.Rational(2, 3) * t2_3 + (-sp.Rational(2, 3) + dv) * I3_3))
# Vary wr first. Its equation is algebraic in wr. Then set wr = wb.
assert sp.diff(L3, sp.diff(wr_f, r_s)) == 0
E_wr_iso = sp.factor(sp.cancel((sp.diff(L3, wr_f) * sp.exp(-u_f - wr_f)).subs({wr_f: wb_f})))
print(f"  EXACT 3rd (radial) constraint E_wr|_{{wr=wb}} = {E_wr_iso}")

# Substitute Hayashi-Shirafuji derivatives u'(r), wb'(r) for:
#  (a) Physical root (pe, qe) with dv = (4 - s^2)/6
#  (b) test2's spurious root p = 4*dv/(dv+2), q = -p
m_s, s_rt = sp.symbols("m s_rt", positive=True)
pe, qe = sp.symbols("pe qe", real=True, nonzero=True)
dln1 = m_s / (r_s * (pe * r_s - m_s))
dln2 = -m_s / (r_s * (qe * r_s + m_s))
up_hs = (pe / 2) * dln1 - (qe / 2) * dln2
wbp_hs = (1 - pe / 2) * dln1 + (1 + qe / 2) * dln2

E_wr_sub = E_wr_iso.subs({sp.diff(u_f, r_s): up_hs, sp.diff(wb_f, r_s): wbp_hs})
# (a) Physical root:
dv_s = (4 - s_rt**2) / 6
pe_s = sp.cancel((4 * dv_s + 2 * s_rt) / (dv_s + 2))
qe_s = sp.cancel((-4 * dv_s + 2 * s_rt) / (dv_s + 2))
E_wr_phys = sp.cancel(E_wr_sub.subs({dv: dv_s, pe: pe_s, qe: qe_s}))
print(f"  3rd constraint on PHYSICAL root (pe, qe):   E_wr = {E_wr_phys}")
assert E_wr_phys == 0

# On the separate q = -p branch use the full rational expression.
# Exclude singular parameterizations and zeros of the radial denominator.
pe_spur = 4 * dv / (dv + 2)
E_wr_spur = sp.factor(E_wr_sub.subs({pe: pe_spur, qe: -pe_spur}))
den_spur = 4*dv*r_s - (dv + 2)*m_s
assert sp.cancel(E_wr_spur - 16*dv*m_s*r_s*(3*dv - 2)/den_spur**2) == 0
assert E_wr_spur.subs({dv: -sp.Rational(1, 5), m_s: 1, r_s: 5}) != 0
print(f"  On q = -p, E_wr = {E_wr_spur}")
print("  This root fails the radial constraint for -2 < dv < 0.")
print("  At dv = 2/3 the algebraic roots coalesce. The Type 8 source test applies.")
