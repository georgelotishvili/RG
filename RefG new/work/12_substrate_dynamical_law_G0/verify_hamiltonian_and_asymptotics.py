"""Module 12 cross-checks for Theorems 3–7.

1. Transverse vector Hamiltonian at k != 0, including da = 9/2.
2. Kretschmann asymptotics for the static isotropic solution at four detunings.
3. Linear TDiff symmetry and the trace coefficient on the q5 = -1/2 slice.
4. Static, massless, zero-charge scalar reduction and a Cassini diagnostic.
5. RefG v6 phase and modulus in the Schwarzschild PG frame, plus the
   small-excitation limit of the cubic operator scale.
"""

import sympy as sp
import numpy as np

if not __debug__:
    raise RuntimeError("Run this script without -O to enable the checks.")

eta = sp.diag(-1, 1, 1, 1)


def sep(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ==============================================================================
# CHECK 1. Nonzero spatial Fourier modes with da*dv != 0.
# ==============================================================================
sep("CHECK 1. VECTOR HAMILTONIAN INCLUDING THE EXCEPTIONAL da = 9/2 CASE")

w, dv, da = sp.symbols("w dv da", real=True)
k = sp.Symbol("k", positive=True)
dt_h01, dz_h01 = sp.symbols("dt_h01 dz_h01", real=True)
dt_h10, dz_h10 = sp.symbols("dt_h10 dz_h10", real=True)
dt_h31, dz_h31 = sp.symbols("dt_h31 dz_h31", real=True)

# Gauge h13 = 0. The total derivative in L_vr leaves the bulk equations unchanged.
ct = sp.Rational(2, 3)
cv = -sp.Rational(2, 3) + dv
ca = sp.Rational(3, 2) + da

dh = {(a, m, n): sp.Integer(0) for a in range(4) for m in range(4) for n in range(4)}
dh[(0, 0, 1)] = dt_h01; dh[(0, 3, 1)] = dz_h01
dh[(1, 0, 0)] = dt_h10; dh[(1, 3, 0)] = dz_h10
dh[(3, 0, 1)] = dt_h31; dh[(3, 3, 1)] = dz_h31

Tr = [[[dh[(a, m, n)] - dh[(a, n, m)] for n in range(4)] for m in range(4)] for a in range(4)]
vr = [sum(eta[a, a] * Tr[a][a][m] for a in range(4)) for m in range(4)]
I1 = sum(eta[l, l] * eta[m, m] * eta[n, n] * Tr[l][m][n]**2 for l in range(4) for m in range(4) for n in range(4))
I2 = sum(eta[l, l] * eta[m, m] * eta[n, n] * Tr[l][m][n] * Tr[m][l][n] for l in range(4) for m in range(4) for n in range(4))
I3 = sum(eta[m, m] * vr[m]**2 for m in range(4))
t2 = sp.Rational(1, 2) * (I1 + I2 - I3)
a2 = -sp.Rational(1, 18) * (I1 - 2 * I2)

L_vr = sp.expand(-sp.Rational(1, 2) * (ct * t2 + cv * I3 + ca * a2) + (dt_h01 * dz_h31 - dz_h01 * dt_h31))

# Canonical momenta before solving the auxiliary equation.
p01 = sp.simplify(sp.diff(L_vr, dt_h01))
p10 = sp.simplify(sp.diff(L_vr, dt_h10))
p31 = sp.simplify(sp.diff(L_vr, dt_h31))
print(f"  p01 = {p01}")
print(f"  p10 = {p10}  (primary constraint)")
print(f"  p31 = {p31}")
assert p10 == 0

# Inverting for both velocities requires dv != 0 and 2*da != 9.
p01_s, p31_s = sp.symbols("p01 p31", real=True)
sol_v = sp.solve([p01 - p01_s, p31 - p31_s], [dt_h01, dt_h31])
H_gen = sp.expand(p01_s * sol_v[dt_h01] + p31_s * sol_v[dt_h31] - L_vr.subs(sol_v))

# For k != 0 the equation for h10 reduces to dH/d(dz_h10) = 0.
dH_dh10 = sp.factor(sp.diff(H_gen, dz_h10))
print(f"  dH/d(dz_h10) = {dH_dh10}")
dz_h10_sol = sp.solve(dH_dh10, dz_h10)[0]
H_red = sp.cancel(H_gen.subs(dz_h10, dz_h10_sol))

# Compare the canonical reduction directly with its block decomposition.
K_ham = sp.Matrix([[sp.factor(sp.diff(H_red, a, b)) for b in (p01_s, p31_s)] for a in (p01_s, p31_s)])
V_ham = sp.Matrix([[sp.factor(sp.diff(H_red, a, b)) for b in (dz_h01, dz_h31)] for a in (dz_h01, dz_h31)])
X_ham = sp.Matrix([[sp.factor(sp.diff(H_red, a, b)) for b in (dz_h01, dz_h31)] for a in (p01_s, p31_s)])
expected_H = (
    -p01_s**2 / (2*dv) + p01_s*dz_h31
    + (2*da - 9)*p31_s**2 / (8*da) + p31_s*dz_h01
)
assert sp.cancel(H_red - expected_H) == 0
assert (K_ham - sp.diag(-1/dv, (2*da - 9)/(4*da))).applyfunc(sp.cancel) == sp.zeros(2)
assert V_ham == sp.zeros(2) and X_ham == sp.Matrix([[0, 1], [1, 0]])
print(f"  Reduced H for da*dv != 0 and da != 9/2 = {expected_H}")

# At da=9/2 the primary constraints p31 = -dz_h10 and p10 = 0
# have an invertible bracket for k != 0. Eliminate this pair directly.
da_star = sp.Rational(9, 2)
L_star = sp.expand(L_vr.subs(da, da_star))
assert sp.simplify(p31.subs(da, da_star) + dz_h10) == 0
assert sp.diff(L_star, dt_h10) == 0
assert sp.expand(sp.diff(L_star, dz_h10) - (dz_h01 - dt_h31)) == 0
H_star = (p01_s * dt_h01 + p31_s * dt_h31 - L_star).subs({
    dz_h10: -p31_s, dt_h01: dz_h31 - p01_s / dv
})
assert sp.cancel(H_star - expected_H.subs(da, da_star)) == 0
print(f"  Constrained H at da = 9/2, dv != 0 is {sp.factor(H_star)}")

# The real quadratic Fourier form pairs fields at opposite momenta.
h01, h10, h31 = sp.symbols("h01 h10 h31", real=True)
L_f_real = sp.expand(L_vr.subs({
    dt_h01: -w * h01, dz_h01: k * h01,
    dt_h10: -w * h10, dz_h10: k * h10,
    dt_h31: -w * h31, dz_h31: k * h31,
}))
constraint_star = sp.diff(L_f_real.subs(da, da_star), h10)
assert sp.expand(constraint_star - k * (k*h01 + w*h31)) == 0
sol_h10_f = sp.solve(sp.diff(L_f_real, h10), h10)[0]
L_f_red = sp.expand(L_f_real.subs(h10, sol_h10_f))
M_vr = sp.Matrix([[sp.factor(sp.diff(L_f_red, a, b)) for b in (h01, h31)] for a in (h01, h31)])
det_vr = sp.factor(M_vr.det())
assert sp.cancel(det_vr + 4*da*dv*(w**2 - k**2)**2/(2*da - 9)) == 0
print(f"  Generic Fourier determinant = {det_vr}")
print("  It is positive for da < 0 and dv < 0 away from w^2 = k^2.")
K_lag = sp.Matrix([[sp.factor(sp.diff(M_vr[i, j], w, 2) / 2) for j in range(2)] for i in range(2)])
G_lag = sp.Matrix([[sp.factor(-sp.diff(M_vr[i, j], k, 2) / 2) for j in range(2)] for i in range(2)])
assert K_lag == sp.diag(-dv, 4 * da / (2 * da - 9))
assert G_lag == sp.diag(-4 * da / (2 * da - 9), dv)
# Each pair of canonical momentum and spatial gradient has one negative
# and one positive eigenvalue. Check the exceptional form independently.
vars4 = [p01_s, dz_h31, p31_s, dz_h01]
for H in (H_red, H_star):
    matrix = sp.hessian(H, vars4) / 2
    assert matrix[:2, 2:] == sp.zeros(2)
    assert matrix[:2, :2].det() == matrix[2:, 2:].det() == -sp.Rational(1, 4)
    assert matrix.det() == sp.Rational(1, 16)
print("  Both block determinants equal -1/4. The Hamiltonian is unbounded below.")

# Regression samples in all sign quadrants, at the degeneracy and beyond it.
for da_v, dv_v in [(-1, -1), (-1, 1), (1, -1), (1, 1), (da_star, -1), (5, 1)]:
    H_case = H_star if da_v == da_star else H_red
    Hn = H_case.subs({da: da_v, dv: dv_v})
    ev = np.linalg.eigvalsh(np.array(sp.hessian(Hn, vars4) / 2, dtype=float))
    assert ev[1] < 0 < ev[2]
    print(f"  da = {da_v}, dv = {dv_v}, eigenvalues = {np.round(ev, 5)}")


# ==============================================================================
# CHECK 2. Static isotropic exterior for -2 < dv < 0.
# ==============================================================================
sep("CHECK 2. LEADING KRETSCHMANN COEFFICIENT")

r, m, pe, qe = sp.symbols("r m pe qe", positive=True)
dln1 = m / (r * (pe * r - m))
dln2 = -m / (r * (qe * r + m))
up_hs = (pe / 2) * dln1 - (qe / 2) * dln2
wbp_hs = (1 - pe / 2) * dln1 + (1 + qe / 2) * dln2
upp_hs = sp.diff(up_hs, r)
wbpp_hs = sp.diff(wbp_hs, r)

# Full exact Kretschmann K = 4 * e^{-4w} * (R01^2 + 2 R02^2 + 2 R12^2 + R23^2)
R01_b = upp_hs + up_hs**2 - up_hs * wbp_hs
R02_b = up_hs * (wbp_hs + 1 / r)
R12_b = -(wbpp_hs + wbp_hs / r)
R23_b = -(wbp_hs**2 + 2 * wbp_hs / r)

f_K_num = sp.lambdify((r, m, pe, qe), 4 * (R01_b**2 + 2 * R02_b**2 + 2 * R12_b**2 + R23_b**2), "numpy")

# Extract the leading power after peeling off the common B^(-4).
s1 = sp.Symbol("s1", positive=True)


def leading_component(component):
    return sp.cancel((component * (1 - m/(pe*r))**2).subs(r, m/(pe*(1 - s1)))).subs(s1, 0)


c01, c02, c12, c23 = map(leading_component, (R01_b, R02_b, R12_b, R23_b))
K_lead = 4 * (c01**2 + 2*c02**2 + 2*c12**2 + c23**2)
assert sp.cancel(K_lead - pe**4*(pe - 2)**2*(7*pe**2 - 4*pe + 12)/(4*m**4)) == 0
print("  Four static isotropic samples with -2 < dv < 0 at s1 = 1e-5")
for dv_v in [-1e-3, -0.05, -0.2, -0.5]:
    m_v = 1.3
    pe_v = (4 * dv_v + 2 * np.sqrt(4 - 6 * dv_v)) / (dv_v + 2)
    qe_v = (-4 * dv_v + 2 * np.sqrt(4 - 6 * dv_v)) / (dv_v + 2)
    s1_v = 1e-5
    r_v = m_v / (pe_v * (1.0 - s1_v))
    s2_v = 1.0 + m_v / (qe_v * r_v)
    B_v = (s1_v**(1.0 - pe_v / 2.0)) * (s2_v**(1.0 + qe_v / 2.0))
    K_exact_v = (B_v**(-4.0)) * f_K_num(r_v, m_v, pe_v, qe_v)
    assert 2 < pe_v < 2.5 and qe_v > 0
    K_asymp_4 = (s1_v**(2 * pe_v - 8)) * (pe_v**4 * (pe_v - 2)**2 * (7 * pe_v**2 - 4 * pe_v + 12) / (4.0 * m_v**4)) * ((1.0 + pe_v / qe_v)**(-2.0 * (2.0 + qe_v)))
    ratio = K_exact_v / K_asymp_4
    print(f"    dv = {dv_v:8.4f} | pe = {pe_v:.6f} | relative residual = {abs(ratio - 1):.5e}")
    assert abs(ratio - 1.0) < 1e-5


# ==============================================================================
# CHECK 3. Linear TDiff symmetry and the STEGR + dq3 kinetic term.
# ==============================================================================
sep("CHECK 3. LINEAR TDiff SYMMETRY AND THE q5 = -1/2 SLICE")

q1, q2, q3, q4, q5 = sp.symbols("q1 q2 q3 q4 q5", real=True)
# Ss here denotes h = delta g. For L_Q = sum(q_i J_i), h_tr = tr(h).
s00, s03, s33, str_ = sp.symbols("h00 h03 h33 hT", real=True)
qv = [-w, sp.Integer(0), sp.Integer(0), k]

# Scalar sector of the metric perturbation in coincident gauge.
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
L_nm_s = sp.expand(q1 * J1 + q2 * J2 + q3 * J3 + q4 * J4 + q5 * J5)

# Use a transverse generator xi_mu = (k, 0, 0, -w) xi_t/2, so that
# q^mu xi_mu = 0 and delta h_mn = q_m xi_n + q_n xi_m.
xi_t = sp.Symbol("xi_t")
L_tdiff_shift = sp.expand(
    L_nm_s.subs({
        s00: s00 - w * k * xi_t,
        s03: s03 + sp.Rational(1, 2) * (w**2 + k**2) * xi_t,
        s33: s33 - w * k * xi_t,
    }) - L_nm_s
)
# The q2/q4 degeneracy holds at quadratic order in metric perturbations.
assert sp.expand(J2 - J4) == 0
L_tdiff_shift = sp.expand(L_tdiff_shift.subs({q1: -sp.Rational(1, 4), q2: sp.Rational(1, 2) - q4}))
assert L_tdiff_shift == 0
print("  The longitudinal TDiff shift cancels at q1=-1/4 and q2+q4=1/2 for all q3, q5.")

# Set q2 and q4 individually as in Bello-Morales et al. arXiv:2406.19355.
# This script checks the linear scalar, with s03 = 0 fixing the TDiff gauge.
dq3 = sp.Symbol("dq3", real=True)
L_td = sp.expand(L_nm_s.subs({
    q1: -sp.Rational(1, 4), q2: sp.Rational(1, 2), q4: 0,
    q5: -sp.Rational(1, 2), q3: sp.Rational(1, 4) + dq3,
}))
h_tr = sp.Symbol("h_tr", real=True)
L_td_h = sp.expand(L_td.subs({s03: 0, s00: s33 + 2 * str_ - h_tr}))
# Eliminate auxiliary s33 and str:
sol_aux_td = sp.solve([sp.diff(L_td_h, s33), sp.diff(L_td_h, str_)], [s33, str_])
L_td_red = sp.factor(sp.expand(L_td_h.subs(sol_aux_td)))
assert sp.expand(L_td_red + dq3 * (w**2 - k**2) * h_tr**2) == 0
print(f"  L_td_red = {L_td_red}. The trace has positive kinetic energy for dq3 < 0.")
print("  See verify_radial_boost_and_tdiff.py for the separate H2 dust constraint on the boundary.")


# ==============================================================================
# CHECK 4. Static V=0 model, no phase source, vanishing scalar charge.
# ==============================================================================
sep("CHECK 4. MASSLESS SCALAR WITH ZERO INDEPENDENT CHARGE")
# ph_p = d(phi / M_Pl)/dr. Divide out M_Pl^2 r^2 A B.

u_p, wb_p, ph_p, xi = sp.symbols("u_p wb_p ph_p xi", real=True)
# NGR radial quadratic form from L_NGR = -(1/2) e (ct t^2 + cv v^2):
Q_ngr = sp.expand(-sp.Rational(1, 2) * (sp.Rational(2, 3) * (u_p - wb_p)**2 + (-sp.Rational(2, 3) + dv) * (u_p + 2 * wb_p)**2))
# Integrate the boundary coupling by parts before imposing the scalar equation.
assert sp.expand(Q_ngr.subs(dv, 0) - (2 * u_p * wb_p + wb_p**2)) == 0
Q_st = (2 * u_p * wb_p + wb_p**2) - xi * ph_p * (u_p + 2 * wb_p) - sp.Rational(1, 2) * ph_p**2
Q_st_zerohair = sp.expand(Q_st.subs(ph_p, -xi * (u_p + 2 * wb_p)))
diff_dv = sp.simplify(Q_st_zerohair - Q_ngr.subs(dv, -xi**2))
print(f"  Q_ngr(dv)          = {Q_ngr}")
print(f"  Q_st (zero hair)   = {Q_st_zerohair}")
print(f"  Q_st - Q_ngr(dv=-xi^2) = {diff_dv}")
assert diff_dv == 0
print("  The reduced radial quadratic forms agree at dv = -xi^2 on this branch.")

# Bertotti, Iess & Tortora, Nature 425, 374 (2003).
# For gamma <= 1 take the lower endpoint of the observed mean +/- 2 sigma.
# This PPN diagnostic assumes long range and no screening.
mean, sigma = sp.Rational(21, 10**6), sp.Rational(23, 10**6)
eps_gamma = 2*sigma - mean
dv_abs_max = eps_gamma / (1 - 2*eps_gamma)
gamma = (dv - 1) / (2*dv - 1)
assert eps_gamma == sp.Rational(25, 10**6)
assert gamma.subs(dv, -dv_abs_max) - 1 == mean - 2*sigma
print(f"  Cassini 2-sigma diagnostic for dv <= 0 gives |dv| <= {float(dv_abs_max):.7e}, "
      f"|xi| <= {float(sp.sqrt(dv_abs_max)):.7e} in the massless model.")


# ==============================================================================
# CHECK 5. Test the substrate on a given Schwarzschild geometry.
# ==============================================================================
sep("CHECK 5. SCHWARZSCHILD PG EQUILIBRIUM AND CUBIC OPERATOR SCALE")
R, M, X00 = sp.symbols("R M X00", positive=True)
v_in = sp.sqrt(2 * M / R)
g_pg = sp.Matrix([[v_in**2 - 1, v_in], [v_in, 1]])
assert g_pg.det() == -1
grad_theta = sp.Matrix([sp.sqrt(2*X00), 0])
X_pg = sp.simplify(-(grad_theta.T * g_pg.inv() * grad_theta)[0] / 2)
assert X_pg == X00 and g_pg.inv().subs(R, 2*M) == sp.Matrix([[-1, 1], [1, 0]])

# At constant phi=0, P=P_X=P_phi=0 suffices for vanishing scalar
# stress, phase current and modulus source, including the mass term.
X, phi, alpha = sp.symbols("X phi alpha", real=True)
P2, M_Pl, mq = sp.symbols("P2 M_Pl mq", positive=True)
X0 = X00 * sp.exp(2 * alpha * phi / M_Pl)
P = P2 * (X - X0)**2 / 2 - mq**2 * phi**2 / 2
equilibrium = {X: X_pg, phi: 0}
assert all(sp.simplify(term.subs(equilibrium)) == 0 for term in (P, P.diff(X), P.diff(phi)))
print("  X = X00 and the v6 scalar sources vanish for R > 0, including R = 2M.")

A_theta = P.diff(X) + 2*X * P.diff(X, 2)
assert sp.simplify(A_theta.subs(equilibrium) - 2*P2*X00) == 0
epsilon = sp.Symbol("epsilon", positive=True)
cs2 = sp.cancel((P.diff(X)/A_theta).subs({X: X00*(1+epsilon), phi: 0}))
assert sp.cancel(cs2 - epsilon/(2 + 3*epsilon)) == 0
assert sp.limit(cs2, epsilon, 0, dir="+") == 0

# v6/theory.tex, eq:strong_coupling, at fixed substrate scale M_sub.
M_sub = sp.Symbol("M_sub", positive=True)
Lambda3_sq = M_sub**2 * epsilon**sp.Rational(7, 4) / (
    sp.sqrt(1 + epsilon) * (2 + 3*epsilon)**sp.Rational(1, 4)
)
power = sp.Rational(7, 8)
prefactor = sp.limit(sp.sqrt(Lambda3_sq) / epsilon**power, epsilon, 0, dir="+")
assert sp.simplify(prefactor - M_sub * 2**(-sp.Rational(1, 8))) == 0
print("  As epsilon -> 0+, c_s^2 and the individual cubic operator scale Lambda_3 vanish.")
print("  The full unitarity scale and dynamical stability remain open.")
