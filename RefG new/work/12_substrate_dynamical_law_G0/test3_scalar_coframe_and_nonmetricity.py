"""G-0 test 3. Linear perturbations of the two alternative models on Minkowski.

Part A tests the scalar-boundary coupling with a standalone canonical scalar.
Part B tests the quadratic non-metricity action in coincident gauge, including
the ordinary static dust source from H2 on the degenerate TDiff boundary.
Use M_Pl = 1 and a nonzero spatial wavenumber k along z in both parts.
"""
import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O to enable symbolic checks.")

print("PART A. Scalar-boundary coupling around phi = 0")
# G(phi) = -xi M_Pl phi gives +xi M_Pl (d_mu phi) v^mu after integrating
# by parts. The metric perturbation is twice the symmetric coframe change.
w = sp.Symbol("w", real=True)
k = sp.Symbol("k", positive=True)
xi = sp.Symbol("xi", real=True)
m_q = sp.Symbol("m_q", nonnegative=True)
eta = sp.diag(-1, 1, 1, 1)
p = [-w, sp.Integer(0), sp.Integer(0), k]

hp, hx, b12 = sp.symbols("hp hx b12")
s01, s31, b01, b31 = sp.symbols("s01 s31 b01 b31")
s00, s03, s33, str_, b03 = sp.symbols("s00 s03 s33 str b03")
phi_s = sp.symbols("phi")

# Scalar, tensor and one representative transverse vector polarization.
s = sp.zeros(4, 4)
s[0, 0] = s00; s[0, 3] = s[3, 0] = s03; s[3, 3] = s33
s[1, 1] = str_ + hp; s[2, 2] = str_ - hp; s[1, 2] = s[2, 1] = hx
s[0, 1] = s[1, 0] = s01; s[3, 1] = s[1, 3] = s31
b = sp.zeros(4, 4)
b[0, 3] = b03; b[3, 0] = -b03
b[0, 1] = b01; b[1, 0] = -b01
b[3, 1] = b31; b[1, 3] = -b31
b[1, 2] = b12; b[2, 1] = -b12
frame_h = s + b

# Factor out i in each Fourier derivative of the coframe.
T = [[[p[m]*frame_h[l, n] - p[n]*frame_h[l, m] for n in range(4)] for m in range(4)] for l in range(4)]
v_dn = [sp.simplify(sum(eta[r, r]*T[r][r][m] for r in range(4))) for m in range(4)]
# At first order in the perturbation h = delta g = 2s the scalar curvature
# is d_m d_n h^{mn} - box tr(h).
div_2v = sp.simplify(-2 * sum(eta[m, m]*p[m]*v_dn[m] for m in range(4)))
R1_metric = sp.simplify(
    -2 * sum(eta[m,m]*eta[n,n]*p[m]*p[n]*s[m,n] for m in range(4) for n in range(4))
    + 2 * sum(eta[m,m]*p[m]**2 for m in range(4)) * sum(eta[n,n]*s[n,n] for n in range(4))
)
assert sp.simplify(div_2v - R1_metric) == 0
print("[PASS] The first-order curvature equals twice the divergence of v.")

# The Fourier bilinear pairs each amplitude with its complex conjugate.
I1 = sum(eta[l,l]*eta[m,m]*eta[n,n]*T[l][m][n]**2 for l in range(4) for m in range(4) for n in range(4))
I2 = sum(eta[l,l]*eta[m,m]*eta[n,n]*T[l][m][n]*T[m][l][n] for l in range(4) for m in range(4) for n in range(4))
I3 = sum(eta[m,m]*v_dn[m]**2 for m in range(4))
T_TEGR = sp.Rational(1, 4)*I1 + sp.Rational(1, 2)*I2 - I3

# Scalar kinetic term: -(1/2) eta^{mn} p_m p_n phi^2 = +(1/2)(w^2 - k^2) phi^2
L_phi_kin = -sp.Rational(1, 2) * sum(eta[m, m]*p[m]**2 for m in range(4)) * phi_s**2
L_mix = xi * sum(eta[m, m]*p[m]*v_dn[m] for m in range(4)) * phi_s
L_sc_tot = sp.expand(-T_TEGR/2 + L_mix + L_phi_kin - m_q**2 * phi_s**2/2)

for bv in (b03, b01, b31, b12):
    assert sp.diff(L_sc_tot, bv) == 0

# The scalar sector permits s03 = s33 = 0. H2 gives s00*rho_s for dust.
rho_s = sp.Symbol("rho_s", positive=True)
L_sc_gauge = sp.simplify(L_sc_tot.subs({hp:0, hx:0, b12:0, s01:0, s31:0, b01:0, b31:0, s03:0, s33:0, b03:0}))
# The s00 constraint fixes str. Retain the scalar mass throughout.
sol_str = sp.solve(sp.diff(L_sc_gauge, s00), str_)[0]
L_phi_eff = sp.factor(L_sc_gauge.subs(str_, sol_str))
expected_phi = ((3*xi**2 + 2)*(w**2 - k**2)/4 - m_q**2/2)*phi_s**2
assert sp.simplify(L_phi_eff - expected_phi) == 0
print("[PASS] The scalar kinetic coefficient is (3 xi^2 + 2)/4.")

# Static Fourier response. At nonzero mass and coupling the ratio depends on k.
fields = (s00, str_, phi_s)
L_st_w0 = L_sc_gauge.subs(w, 0) + s00 * rho_s
sol_w0 = sp.solve([sp.diff(L_st_w0, u) for u in fields], fields)
ratio_phi = sp.factor(sol_w0[str_] / sol_w0[s00])
expected_ratio = ((1 + xi**2)*k**2 + m_q**2) / ((1 + 2*xi**2)*k**2 + m_q**2)
assert sp.cancel(ratio_phi - expected_ratio) == 0
gamma_massless = sp.cancel(ratio_phi.subs(m_q, 0))
assert sp.cancel(gamma_massless - (1 + xi**2)/(1 + 2*xi**2)) == 0
omega_bd = xi**(-2)  # xi != 0
assert sp.cancel(gamma_massless - (1 + omega_bd)/(2 + omega_bd)) == 0
assert sp.limit(ratio_phi.subs(m_q, sp.Symbol("mass", positive=True)), k, 0) == 1
assert sp.cancel(sol_w0[s00].subs(xi, 0) - rho_s/(2*k**2)) == 0
print("[PASS] Psi(k)/Phi(k) =", ratio_phi)
print("       The massless ratio matches linear Brans-Dicke with omega = xi^(-2) for xi != 0.")

print("\nPART B. Linear non-metricity and ordinary matter")
# In coincident gauge Q_{a m n} = d_a g_{m n}. The trace variable below
# uses the metric perturbation h = delta g = 2s. The action contains
# M_Pl^2 L_Q / 2, with L_Q = sum q_i J_i.
q1, q2, q3, q4, q5 = sp.symbols("q1 q2 q3 q4 q5", real=True)
h = 2*s
Q = [[[p[a] * h[m, n] for n in range(4)] for m in range(4)] for a in range(4)]
Q_tr = [sum(eta[m,m]*Q[a][m][m] for m in range(4)) for a in range(4)]
Qt_tr = [sum(eta[m,m]*Q[m][m][a] for m in range(4)) for a in range(4)]

J1 = sum(eta[a,a]*eta[m,m]*eta[n,n]*Q[a][m][n]**2 for a in range(4) for m in range(4) for n in range(4))
J2 = sum(eta[a,a]*eta[m,m]*eta[n,n]*Q[a][m][n]*Q[m][a][n] for a in range(4) for m in range(4) for n in range(4))
J3 = sum(eta[a,a]*Q_tr[a]**2 for a in range(4))
J4 = sum(eta[a,a]*Qt_tr[a]**2 for a in range(4))
J5 = sum(eta[a,a]*Q_tr[a]*Qt_tr[a] for a in range(4))

# Only the sum q2 + q4 is fixed by this linear comparison. The usual
# nonlinear STEGR representative has q2 = 1/2 and q4 = 0 separately.
assert sp.expand(J2 - J4) == 0
L_TEGR_sym = sp.expand(-T_TEGR.subs({b03:0, b01:0, b31:0, b12:0})/2)
L_Q = sp.expand(q1*J1 + q2*J2 + q3*J3 + q4*J4 + q5*J5)
poly_diff = sp.Poly(L_Q/2 - L_TEGR_sym, hp, hx, s01, s31, s00, s03, s33, str_, w, k)
sol_stegr = sp.solve(poly_diff.coeffs(), [q1, q2, q3, q5], dict=True)
assert sol_stegr == [{q1: -sp.Rational(1, 4), q2: sp.S.Half - q4,
                      q3: sp.Rational(1, 4), q5: -sp.S.Half}]
print("[PASS] Linear STEGR match", sol_stegr[0])

# Tensor and one transverse vector polarization. The scalar and vector
# TDiff generators are both null directions on the entire TDiff plane.
plane = {q1: -sp.Rational(1, 4), q2: sp.S.Half - q4}
M_Qvec = sp.hessian(L_Q/2, (s01, s31))
assert sp.expand(sp.diff(L_Q/2, hp, 2) + 8*q1*(w**2 - k**2)) == 0
assert sp.solve(sp.expand(M_Qvec[0, 0]).coeff(w, 2), q4) == [-2*q1 - q2]
assert (M_Qvec.subs(plane) * sp.Matrix([-w, k])).applyfunc(sp.expand) == sp.zeros(2, 1)
L_sc = sp.expand(L_Q.subs(plane).subs({hp:0, hx:0, s01:0, s31:0}))
generator = -w*k*(L_sc.diff(s00) + L_sc.diff(s33)) + (w**2 + k**2)*L_sc.diff(s03)/2
assert sp.expand(generator) == 0

# Choose s03 = 0. The trace H = tr(h) remains TDiff invariant.
H = sp.Symbol("H", real=True)
s00_trace = sp.solve(sp.Eq((eta*h).trace(), H), s00)[0]
L_trace = sp.expand(L_sc.subs({s03: 0, s00: s00_trace}))
aux = sp.solve([L_trace.diff(s33), L_trace.diff(str_)], [s33, str_])
C = 12*q5**2 + 4*q5 + 1 - 8*q3
assert sp.cancel(L_trace.subs(aux) - C*(w**2 - k**2)*H**2/8) == 0
print("[PASS] The vacuum trace has positive kinetic energy for C > 0.")
print("       C = 12 q5^2 + 4 q5 + 1 - 8 q3. The boundary C = 0 is degenerate.")

# At w = 0 the shift drops out. Keep the lapse and longitudinal metric
# perturbation until after variation. rho_s is a nonzero Fourier source.
L_dust = sp.expand(L_sc.subs(w, 0)/2 + s00*rho_s)
assert L_dust.diff(s03) == 0
dust_fields = (s00, s33, str_)
E = sp.Matrix([L_dust.diff(field) for field in dust_fields])
matrix = E.jacobian(dust_fields)
A = 2*q5 + 1
assert sp.expand(matrix.det() - 2*k**6*C) == 0
regular = sp.solve(E, dust_fields)
gamma_td = sp.cancel(regular[str_] / regular[s00])
assert sp.cancel(gamma_td - (C - A**2)/(C + A**2)) == 0
print("[PASS] For C > 0 the static ratio is (C - A^2)/(C + A^2), A = 2 q5 + 1.")

# On C = 0 the vacuum quadratic form is a trace shift of linear STEGR.
# The field transformation is singular only at the Weyl point q5 = -1/4.
boundary = {q3: (12*q5**2 + 4*q5 + 1)/8}
shift = -(q5 + sp.S.Half)
delta = shift*(eta*h).trace()/2
shifted = {s00: s00 - delta, s33: s33 + delta, str_: str_ + delta}
L_shifted = L_Q.subs(sol_stegr[0]).subs(shifted, simultaneous=True)
assert sp.expand(L_Q.subs(plane).subs(boundary) - L_shifted) == 0
assert sp.solve(1 + 4*shift, q5) == [-sp.Rational(1, 4)]

# Project the unmodified H2 source along the vacuum null vector. This
# avoids dividing by a zero determinant in the generic static solution.
null = sp.Matrix([-A, -(6*q5 + 1), A])
assert (matrix.subs(boundary) * null).applyfunc(sp.expand) == sp.zeros(3, 1)
assert sp.expand(null.dot(E.subs(boundary)) + A*rho_s) == 0
for value in (-sp.Rational(1, 4), sp.S.Zero):
    assert sp.linsolve(E.subs(boundary).subs(q5, value), dust_fields) == sp.EmptySet
stegr_response = sp.linsolve(E.subs(boundary).subs(q5, -sp.S.Half), dust_fields)
assert stegr_response == sp.FiniteSet((rho_s/(2*k**2), s33, rho_s/(2*k**2)))
print("[PASS] H2 dust on C = 0 requires (2 q5 + 1) rho_s = 0.")
print("       The Weyl point fails the linear dust test. STEGR recovers the GR potentials.")
