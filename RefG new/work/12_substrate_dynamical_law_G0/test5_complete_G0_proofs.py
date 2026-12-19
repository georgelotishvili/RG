"""G-0, test 5. Symbolic checks and numerical illustrations.

5.1 Pure tetrad LLI at fixed zero spin connection and a 2D pullback check.
5.2 Vector constraints for Types 2 and 3, and the separate da = 9/2 branch.
5.3 Stationary response to a conserved metric source at measured Newton constant.
5.4 Static isotropic curvature, critical impact parameter and shell law.
5.5 Radial boost on a time-dependent Cartesian isotropic tetrad.
5.6 Clock and radial ruler factors for the Schwarzschild exterior.
"""

import sympy as sp
import numpy as np

if not __debug__:
    raise RuntimeError("Run this script without -O to enable the checks.")

sp.init_printing(use_unicode=False)

eta = sp.diag(-1, 1, 1, 1)


def sep(title):
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)


# ==============================================================================
# 5.1 Local Lorentz variations at fixed spin connection and a 2D curvature check
# ==============================================================================
sep("5.1 QUADRATIC LORENTZ VARIATIONS AT FIXED ZERO SPIN CONNECTION")

# Linearized coframe e^a_mu = delta^a_mu + h^a_mu(x), split into symmetric s_{ab} and
# antisymmetric Lorentz rotation b_{ab} = -b_{ba}: h_{ab} = s_{ab} + b_{ab}.
# Under an arbitrary local Lorentz transformation delta e^a_mu = Lambda^a_b(x) e^b_mu,
# at linear order delta s_{ab} = 0 and delta b_{ab} = Lambda_{ab}(x).
# Thus LLI holds at quadratic order iff the quadratic Lagrangian is INDEPENDENT of b_{ab}
# (up to a total derivative, i.e., in Fourier space the quadratic form has ZERO dependence on b_{ab}!).

w = sp.Symbol("w", real=True)
k = sp.Symbol("k", positive=True)
dv, da = sp.symbols("dv da", real=True)
ct = sp.Rational(2, 3)
cv = -sp.Rational(2, 3) + dv
ca = sp.Rational(3, 2) + da  # Exact TEGR value with a_m = (1/6) eps_{mnrs} T^{nrs}: a^2 = -(1/18)(I1 - 2 I2) => ca_TEGR = 3/2!

# Build general Fourier mode with wavevector q_mu = (-w, 0, 0, k)
q = [-w, sp.Integer(0), sp.Integer(0), k]

# Independent symmetric s_{ab} (10) and antisymmetric b_{ab} (6)
s_vars = {}
b_vars = {}
for a in range(4):
    for b in range(a, 4):
        s_vars[(a, b)] = sp.Symbol(f"s{a}{b}")
        s_vars[(b, a)] = s_vars[(a, b)]
for a in range(4):
    for b in range(a + 1, 4):
        b_vars[(a, b)] = sp.Symbol(f"b{a}{b}")
        b_vars[(b, a)] = -b_vars[(a, b)]
for a in range(4):
    b_vars[(a, a)] = sp.Integer(0)

# h_{a b} = eta_{a c} h^c_b = s_{ab} + b_{ab}
h_lo = [[s_vars[(a, b)] + b_vars[(a, b)] for b in range(4)] for a in range(4)]

# T_{a m n} = i (q_m h_{a n} - q_n h_{a m}); for Hermitian quadratic form drop overall i^2 = -1 -> keep track of exact sign!
# In real space: d_m h_{a n} -> i q_m h_{a n}, and real quadratic form int (d f)^2 -> int q^2 |f|^2
# Specifically: (d_m f)(d_n g) -> + q_m q_n f* g (since (-i q_m)(+i q_n) = + q_m q_n).
# Let's form T_q[a][m][n] = q_m h_{a n} - q_n h_{a m}; then T_real^2 <-> + T_q^2!
T = [[[q[m] * h_lo[a][n] - q[n] * h_lo[a][m] for n in range(4)] for m in range(4)] for a in range(4)]

# Irreducible pieces:
# v_m = T^a_{a m} = eta^{ab} T_{a b m}
v_vec = [sum(eta[a, a] * T[a][a][m] for a in range(4)) for m in range(4)]

# Levi-Civita eps_{a b c d} with eps_{0123} = +1
def levi_civita(i, j, l, m):
    idx = [i, j, l, m]
    if len(set(idx)) < 4:
        return 0
    inv = 0
    for p in range(4):
        for r in range(p + 1, 4):
            if idx[p] > idx[r]:
                inv += 1
    return -1 if (inv % 2) else 1

# a_m = (1/6) eps_{m n r s} T^{n r s}
a_vec = []
for m in range(4):
    val = sp.Integer(0)
    for n in range(4):
        for r in range(4):
            for s in range(4):
                lc = levi_civita(m, n, r, s)
                if lc != 0:
                    val += lc * eta[n, n] * eta[r, r] * eta[s, s] * T[n][r][s]
    a_vec.append(sp.Rational(1, 6) * val)

# t_{a m n} = (1/2)(T_{a m n} + T_{m a n}) + (1/6)(eta_{n a} v_m + eta_{n m} v_a) - (1/3) eta_{a m} v_n
t_ten = [[[
    sp.Rational(1, 2) * (T[a][m][n] + T[m][a][n])
    + sp.Rational(1, 6) * (eta[n, a] * v_vec[m] + eta[n, m] * v_vec[a])
    - sp.Rational(1, 3) * eta[a, m] * v_vec[n]
    for n in range(4)] for m in range(4)] for a in range(4)]

# Contractions (positive sign corresponds to real-space T^2 = + (q_m h - q_n h)^2)
t2 = sum(eta[a, a] * eta[m, m] * eta[n, n] * t_ten[a][m][n]**2
         for a in range(4) for m in range(4) for n in range(4))
v2 = sum(eta[m, m] * v_vec[m]**2 for m in range(4))
a2 = sum(eta[m, m] * a_vec[m]**2 for m in range(4))

# L_NGR = -(1/2) (ct t^2 + cv v^2 + ca a^2)
L_ngr = sp.expand(-sp.Rational(1, 2) * (ct * t2 + cv * v2 + ca * a2))

# Check dependence on ALL 6 antisymmetric Lorentz parameters b_{ab}:
b_list = [b_vars[(a, b)] for a in range(4) for b in range(a + 1, 4)]
print("Exact derivatives dL_NGR / db_{ab} (vanishing for ALL s, b <=> Local Lorentz Invariance):")
all_zero_at_tegr = True
for bv in b_list:
    deriv = sp.factor(sp.diff(L_ngr, bv))
    at_tegr = sp.simplify(deriv.subs({dv: 0, da: 0}))
    if at_tegr != 0:
        all_zero_at_tegr = False
    print(f"  dL / d({bv}) = {deriv}")
print(f"All 6 Lorentz derivatives vanish at (dv=0, da=0)? {all_zero_at_tegr}")
assert all_zero_at_tegr, "TEGR must be locally Lorentz invariant!"

# Check uniqueness: can ANY (dv, da) != (0, 0) make all 6 derivatives vanish?
# Look at coefficients of b01, b12:
coeff_b01_sq = sp.simplify(sp.diff(L_ngr, b_vars[(0, 1)], 2) / 2)
coeff_b03_sq = sp.simplify(sp.diff(L_ngr, b_vars[(0, 3)], 2) / 2)
coeff_b12_sq = sp.simplify(sp.diff(L_ngr, b_vars[(1, 2)], 2) / 2)
print(f"  Quadratic coeff of b01^2: {sp.factor(coeff_b01_sq)}")
print(f"  Quadratic coeff of b03^2: {sp.factor(coeff_b03_sq)}")
print(f"  Quadratic coeff of b12^2: {sp.factor(coeff_b12_sq)}")
assert sp.expand(coeff_b03_sq + dv*(w**2 - k**2)/2) == 0
assert sp.expand(coeff_b12_sq + 2*da*(w**2 - k**2)/9) == 0
assert sp.expand(coeff_b01_sq + dv*w**2/2 + 2*da*k**2/9) == 0
print("All six orientation variations vanish identically iff dv = da = 0.")

# A two-dimensional example of a nondegenerate pullback of a flat metric.
t_s, r_s = sp.symbols("t r", real=True)
X0 = sp.Function("X0")(t_s, r_s)
X1 = sp.Function("X1")(t_s, r_s)
e_int = sp.Matrix([[sp.diff(X0, t_s), sp.diff(X0, r_s)],
                   [sp.diff(X1, t_s), sp.diff(X1, r_s)]])
eta2 = sp.diag(-1, 1)
g_int = sp.simplify(e_int.T * eta2 * e_int)
# Check torsion T^a_{01} = d_0 e^a_1 - d_1 e^a_0:
T0_01 = sp.simplify(sp.diff(e_int[0, 1], t_s) - sp.diff(e_int[0, 0], r_s))
T1_01 = sp.simplify(sp.diff(e_int[1, 1], t_s) - sp.diff(e_int[1, 0], r_s))
# Evaluate R^0_101 in these coordinates.
ginv = g_int.inv()
coords2 = [t_s, r_s]
Gam2 = [[[sp.Rational(1, 2) * sum(ginv[l, s] * (sp.diff(g_int[s, m], coords2[n]) + sp.diff(g_int[s, n], coords2[m]) - sp.diff(g_int[m, n], coords2[s]))
                                  for s in range(2))
          for n in range(2)] for m in range(2)] for l in range(2)]
R_0101 = sp.simplify(
    sp.diff(Gam2[0][1][1], t_s) - sp.diff(Gam2[0][0][1], r_s)
    + sum(Gam2[0][s][0] * Gam2[s][1][1] - Gam2[0][s][1] * Gam2[s][0][1] for s in range(2))
)
print(f"\nIntegrable crystal coframe e^a_mu = d_mu X^a check (general nonlinear X0(t,r), X1(t,r)):")
print(f"  T^0_01 = {T0_01}, T^1_01 = {T1_01}, Riemann R^0_101 = {R_0101}")
assert T0_01 == 0 and T1_01 == 0 and R_0101 == 0
print("The integrable 2D coframe passes the torsion and curvature check.")


# ==============================================================================
# 5.2 REAL-SPACE HAMILTONIAN / LEGENDRE AUDIT OF BRANCH 2 & BRANCH 3 VECTOR MODES
# ==============================================================================
sep("5.2 EXACT REAL-SPACE HAMILTONIAN AUDIT OF VECTOR SECTOR (BRANCH 2 & BRANCH 3)")

# Take the transverse vector sector (index 1, propagating along z with t, z derivatives):
# Fields: h01 = s01 + b01, h10 = s01 - b01, h31 = s13 - b13, h13 = s13 + b13
# Under a diffeomorphism the row h_{1 mu} shifts by d_mu xi_1.
s01, b01, s13, b13 = s_vars[(0, 1)], b_vars[(0, 1)], s_vars[(1, 3)], b_vars[(1, 3)]
all_pos_syms = ([s_vars[(a, b)] for a in range(4) for b in range(a, 4)]
                + [b_vars[(a, b)] for a in range(4) for b in range(a + 1, 4)])
vec_subs = {v: 0 for v in all_pos_syms if v not in (s01, b01, s13, b13)}
L_vec = sp.expand(L_ngr.subs(vec_subs))

# Check diffeo symmetry: delta h_{10} = -i w xi1, delta h_{13} = i k xi1, delta h_{01} = 0, delta h_{31} = 0
# Since h_{01} = s01 + b01, h_{10} = s01 - b01, h_{13} = s13 + b13, h_{31} = s13 - b13:
#   delta s01 = -i w xi1 / 2, delta b01 = +i w xi1 / 2
#   delta s13 = +i k xi1 / 2, delta b13 = +i k xi1 / 2
# Check gauge fixing xi_1 such that h_{13} = 0 (i.e. s13 = -b13), keeping (h01, h10, h31):
h01, h10, h31, h13 = sp.symbols("h01 h10 h31 h13")
h_map = {
    s01: (h01 + h10) / 2,
    b01: (h01 - h10) / 2,
    s13: (h13 + h31) / 2,
    b13: (h13 - h31) / 2,
}
L_vec_h = sp.expand(L_vec.subs(h_map))
# Verify diffeo invariance: shift h10 -> h10 - w*xi, h13 -> h13 + k*xi
xi_g = sp.Symbol("xi_g")
diff_diffeo = sp.simplify(L_vec_h.subs({h10: h10 - w * xi_g, h13: h13 + k * xi_g}) - L_vec_h)
print(f"Vector diffeo invariance check (must be 0): {diff_diffeo}")
assert diff_diffeo == 0

# For k != 0 set h13 = 0. Construct the time-domain Lagrangian directly.
dt_h01, dz_h01 = sp.symbols("dt_h01 dz_h01", real=True)
dt_h10, dz_h10 = sp.symbols("dt_h10 dz_h10", real=True)
dt_h31, dz_h31 = sp.symbols("dt_h31 dz_h31", real=True)
dt_h13, dz_h13 = sp.symbols("dt_h13 dz_h13", real=True)

# Exact real-space derivative map: d_m h_{a n}
# Nonzero h_{a n} are (0,1), (1,0), (3,1), (1,3), depending only on t (m=0) and z (m=3).
dh = {}
for a in range(4):
    for m in range(4):
        for n in range(4):
            dh[(a, m, n)] = sp.Integer(0)
dh[(0, 0, 1)] = dt_h01; dh[(0, 3, 1)] = dz_h01
dh[(1, 0, 0)] = dt_h10; dh[(1, 3, 0)] = dz_h10
dh[(3, 0, 1)] = dt_h31; dh[(3, 3, 1)] = dz_h31
dh[(1, 0, 3)] = dt_h13; dh[(1, 3, 3)] = dz_h13

Tr = [[[dh[(a, m, n)] - dh[(a, n, m)] for n in range(4)] for m in range(4)] for a in range(4)]
vr = [sum(eta[a, a] * Tr[a][a][m] for a in range(4)) for m in range(4)]
ar = []
for m in range(4):
    val = sp.Integer(0)
    for n in range(4):
        for r in range(4):
            for s in range(4):
                lc = levi_civita(m, n, r, s)
                if lc != 0:
                    val += lc * eta[n, n] * eta[r, r] * eta[s, s] * Tr[n][r][s]
    ar.append(sp.Rational(1, 6) * val)
tr = [[[
    sp.Rational(1, 2) * (Tr[a][m][n] + Tr[m][a][n])
    + sp.Rational(1, 6) * (eta[n, a] * vr[m] + eta[n, m] * vr[a])
    - sp.Rational(1, 3) * eta[a, m] * vr[n]
    for n in range(4)] for m in range(4)] for a in range(4)]

tr2 = sum(eta[a, a] * eta[m, m] * eta[n, n] * tr[a][m][n]**2 for a in range(4) for m in range(4) for n in range(4))
vr2 = sum(eta[m, m] * vr[m]**2 for m in range(4))
ar2 = sum(eta[m, m] * ar[m]**2 for m in range(4))

L_vec_real = sp.expand(-sp.Rational(1, 2) * (ct * tr2 + cv * vr2 + ca * ar2))
# Fix gauge h13 = 0 (so dt_h13 = 0, dz_h13 = 0):
L_vr = sp.expand(L_vec_real.subs({dt_h13: 0, dz_h13: 0}))

# Add a total derivative to simplify the canonical momenta.
L_vr_clean = sp.expand(L_vr + (dt_h01 * dz_h31 - dz_h01 * dt_h31))

print("\nExact real-space vector Lagrangian (gauge h13 = 0, total div dt_h01*dz_h31 - dz_h01*dt_h31 removed):")
print("  Type 6 (TEGR, dv=0, da=0):")
print("    L =", sp.factor(L_vr_clean.subs({dv: 0, da: 0})))

print("\n  Type 2 (twist detuning, dv=0, da<0):")
L_b2 = sp.expand(L_vr_clean.subs({dv: 0}))
print("    L =", L_b2)
p01_b2 = sp.simplify(sp.diff(L_b2, dt_h01))
p10_b2 = sp.simplify(sp.diff(L_b2, dt_h10))
p31_b2 = sp.simplify(sp.diff(L_b2, dt_h31))
print(f"    p01 = {p01_b2}  (EXACT primary constraint!)")
print(f"    p10 = {p10_b2}  (EXACT primary constraint!)")
print(f"    p31 = {p31_b2}")
assert p01_b2 == 0 and p10_b2 == 0
p31_sym = sp.Symbol("p31")
dt_h31_sol = sp.solve(p31_b2 - p31_sym, dt_h31)[0]
H_b2 = sp.simplify(p31_sym * dt_h31_sol - L_b2.subs(dt_h31, dt_h31_sol))
print("    Exact Hamiltonian H_b2(p31, dz_h01, dz_h10) =", sp.factor(H_b2))
# For k != 0 spatial derivatives of the auxiliary equations can be inverted.
c1_b2 = sp.factor(sp.diff(H_b2, dz_h10))
c2_b2 = sp.factor(sp.diff(H_b2, dz_h01))
print("    Constraint dH/d(dz_h10) = 0:", c1_b2)
print("    Constraint dH/d(dz_h01) = 0:", c2_b2)
sol_c_b2 = sp.solve([c1_b2, c2_b2], [p31_sym, dz_h10])
print("    Simultaneous constraint solution:", sol_c_b2)
assert sol_c_b2 == {p31_sym: 0, dz_h10: 0}
print("    The constraints set p31 = 0 and dz_h10 = 0 for k != 0.")

# Check b12 in real space!
dt_b12, dz_b12 = sp.symbols("dt_b12 dz_b12", real=True)
dh_ax = {(a, m, n): sp.Integer(0) for a in range(4) for m in range(4) for n in range(4)}
dh_ax[(1, 0, 2)] = dt_b12; dh_ax[(1, 3, 2)] = dz_b12
dh_ax[(2, 0, 1)] = -dt_b12; dh_ax[(2, 3, 1)] = -dz_b12
Tra = [[[dh_ax[(a, m, n)] - dh_ax[(a, n, m)] for n in range(4)] for m in range(4)] for a in range(4)]
vra = [sum(eta[a, a] * Tra[a][a][m] for a in range(4)) for m in range(4)]
ara = []
for m in range(4):
    val = sp.Integer(0)
    for n in range(4):
        for r in range(4):
            for s in range(4):
                lc = levi_civita(m, n, r, s)
                if lc != 0:
                    val += lc * eta[n, n] * eta[r, r] * eta[s, s] * Tra[n][r][s]
    ara.append(sp.Rational(1, 6) * val)
tra = [[[
    sp.Rational(1, 2) * (Tra[a][m][n] + Tra[m][a][n])
    + sp.Rational(1, 6) * (eta[n, a] * vra[m] + eta[n, m] * vra[a])
    - sp.Rational(1, 3) * eta[a, m] * vra[n]
    for n in range(4)] for m in range(4)] for a in range(4)]
L_ax_real = sp.factor(-sp.Rational(1, 2) * (
    ct * sum(eta[a, a] * eta[m, m] * eta[n, n] * tra[a][m][n]**2 for a in range(4) for m in range(4) for n in range(4))
    + cv * sum(eta[m, m] * vra[m]**2 for m in range(4))
    + ca * sum(eta[m, m] * ara[m]**2 for m in range(4))
))
print(f"    Exact real-space axial b12 Lagrangian: L_ax = {L_ax_real}")
assert sp.expand(L_ax_real + 2*da*(dt_b12**2-dz_b12**2)/9) == 0
print("    A positive-energy axial mode propagates when da < 0.")

print("\n  Vector sector at da=0, dv!=0:")
L_b3 = sp.expand(L_vr_clean.subs({da: 0}))
print("    L =", L_b3)
p01_b3 = sp.simplify(sp.diff(L_b3, dt_h01))
p10_b3 = sp.simplify(sp.diff(L_b3, dt_h10))
p31_b3 = sp.simplify(sp.diff(L_b3, dt_h31))
print(f"    p01 = {p01_b3}")
print(f"    p10 = {p10_b3}  (EXACT primary constraint!)")
print(f"    p31 = {p31_b3}")
assert p10_b3 == 0
p01_sym = sp.Symbol("p01")
sol_vel_b3 = sp.solve([p01_b3 - p01_sym, p31_b3 - p31_sym], [dt_h01, dt_h31])
H_b3 = sp.simplify(p01_sym * sol_vel_b3[dt_h01] + p31_sym * sol_vel_b3[dt_h31]
                   - L_b3.subs(sol_vel_b3))
print("    Exact Hamiltonian H_b3(p01, p31, dz_h01, dz_h10, dz_h31) =", sp.expand(H_b3))
# Vary w.r.t. Lagrange multiplier h10 (p10 = 0):
c1_b3 = sp.factor(sp.diff(H_b3, dz_h10))
print("    Primary-induced constraint dH/d(dz_h10) = 0:", c1_b3)
# p31 = 0 is preserved only when d_z p01 = 0, hence p01 = 0 at k != 0.
assert c1_b3 == p31_sym
assert sp.diff(H_b3, dz_h31) == p01_sym
assert sp.simplify(H_b3.subs({p01_sym: 0, p31_sym: 0})) == 0
# Check the auxiliary equation in Fourier space independently.
L_b3_f = sp.expand(L_vec_h.subs({h13: 0, da: 0}))
sol_h10_f = sp.solve(sp.diff(L_b3_f, h10), h10)[0]
L_b3_f_red = sp.factor(sp.expand(L_b3_f.subs(h10, sol_h10_f)))
print(f"    Exact Fourier-space reduced vector Lagrangian (Branch 3): L_b3_red = {L_b3_f_red}")
assert sp.expand(L_b3_f_red + dv*(w*h01 + k*h31)**2 / 2) == 0
print("    No propagating vector mode at k != 0.")

# The velocity inversion for p31 above is singular at da=9/2. Keep both
# primary constraints p10 = 0, p31 + dz_h10 = 0 before reducing. Their
# Poisson bracket is a spatial derivative, invertible at k != 0.
L_exc = sp.expand(L_vr_clean.subs(da, sp.Rational(9, 2)))
assert sp.diff(L_exc, dt_h10) == 0
assert sp.diff(L_exc, dt_h31) == -dz_h10
assert sp.diff(L_exc, dz_h10) == dz_h01 - dt_h31
# For dv != 0 the (h01,h31) pairs remain canonical on the constraint surface.
v01_exc = sp.solve(sp.diff(L_exc, dt_h01) - p01_sym, dt_h01)[0]
H_exc = sp.expand((p01_sym*dt_h01 + p31_sym*dt_h31 - L_exc).subs({
    dt_h01: v01_exc, dz_h10: -p31_sym
}))
assert sp.expand(H_exc + p01_sym**2/(2*dv) - p01_sym*dz_h31 - p31_sym*dz_h01) == 0
for pair in [(p01_sym, dz_h31), (p31_sym, dz_h01)]:
    assert (sp.hessian(H_exc, pair)/2).det() == -sp.Rational(1, 4)
# At dv=0 variation in h01 sets dz_h10=0 and hence p31=0 for k != 0.
assert sp.diff(L_exc.subs(dv, 0), dz_h01) == dz_h10
assert sp.diff(L_exc.subs(dv, 0), dt_h01) == 0
print("    da = 9/2, dv != 0. The reduced Hamiltonian is unbounded below:", H_exc)


# ==============================================================================
# 5.3 EXACT GRAVITOMAGNETIC / FRAME-DRAGGING COUPLING TO SYMMETRIC ROTATING MATTER T_{0i}
# ==============================================================================
sep("5.3 ROTATING SYMMETRIC SOURCE (T_01 != 0): FRAME DRAGGING IN BRANCH 2 & BRANCH 3")

# Coupling 1/2 delta g_mn T^mn = s_mn T^mn includes both off-diagonal
# entries. Divide the action by M_Pl^2. A transverse stationary source
# at k != 0 has physical lower-index stress T01_phys.
T01_phys, J = sp.symbols("T01_phys J", real=True)
M_Pl = sp.Symbol("M_Pl", positive=True)
current = -2*T01_phys / M_Pl**2
T_phys = sp.zeros(4)
T_phys[0, 1] = T_phys[1, 0] = T01_phys
s_mat = sp.Matrix(4, 4, lambda i, j: s_vars[(i, j)])
L_int = sp.trace(s_mat * eta * T_phys * eta) / M_Pl**2
assert sp.expand(L_int - s01*current) == 0
L_gm = sp.expand(L_vec.subs(w, 0) + s01*J)
assert sp.diff(L_gm, s01) == 2*k**2*s01 + J
assert sp.diff(L_gm, b01) == -4*da*k**2*b01/9
# Solve after specializing da, since the antisymmetric equation loses rank.
def stationary_solutions(L):
    return sp.linsolve([L.diff(s01), L.diff(b01)], (s01, b01))


s_response = -J/(2*k**2)
assert stationary_solutions(L_gm) == sp.FiniteSet((s_response, 0))
assert stationary_solutions(L_gm.subs(da, 0)) == sp.FiniteSet((s_response, b01))
assert s_response.subs(J, current) == T01_phys/(k**2 * M_Pl**2)
print("  s01 = -J/(2 k^2), J = -2 T01_phys/M_Pl^2.")
print("  b01 = 0 for da != 0. For da = 0 the stationary equations leave b01 free.")

# Calibrate the bare stiffness by the static dust sector of the same action.
# For this transverse wavevector, s11=s22=psi, s00=lapse, s33=s03=0.
lapse, psi, rho_s = sp.symbols("lapse psi rho_s")
dust = {v: 0 for v in all_pos_syms}
dust.update({s_vars[(0, 0)]: lapse, s_vars[(1, 1)]: psi, s_vars[(2, 2)]: psi})
L_dust = L_ngr.subs(dust).subs(w, 0) + rho_s*lapse
eq_dust = [L_dust.diff(var) for var in (lapse, psi)]
dust_sol = sp.solve(eq_dust, (lapse, psi))
G_ratio = sp.factor(dust_sol[lapse] / dust_sol[lapse].subs(dv, 0))
gamma = sp.factor(dust_sol[psi] / dust_sol[lapse])
response_ratio = sp.cancel(1/G_ratio)
assert sp.cancel(response_ratio - (3*dv-2)/(2*(2*dv-1))) == 0
assert sp.cancel(response_ratio - (1 + gamma)/2) == 0
assert response_ratio.subs(dv, 0) == 1
assert response_ratio.subs(dv, -1) == sp.Rational(5, 6)
assert sp.linsolve([e.subs(dv, sp.Rational(2, 3)) for e in eq_dust],
                   (lapse, psi)) == sp.EmptySet
assert G_ratio.subs(dv, sp.Rational(1, 2)) == 0
print("  At fixed measured G_N the stationary metric response relative to GR is",
      response_ratio, "= (1 + gamma)/2 wherever the Newtonian calibration exists.")


# ==============================================================================
# 5.4 EXACT STRONG-FIELD STRUCTURE OF HAYASHI-SHIRAFUJI (dv != 0)
# ==============================================================================
sep("5.4 STATIC CURVATURE, CRITICAL IMPACT PARAMETER AND SHELL LAW")

r, m = sp.symbols("r m", positive=True)
pe, qe = sp.symbols("pe qe", positive=True)

# Exact Hayashi-Shirafuji isotropic metric:
# ds^2 = -A(r)^2 dt^2 + B(r)^2 (dr^2 + r^2 dOmega^2)
# A = (1 - m/(pe r))^(pe/2) (1 + m/(qe r))^(-qe/2)
# B = (1 - m/(pe r))^(1 - pe/2) (1 + m/(qe r))^(1 + qe/2)
# Let x = m/r (so r -> m/pe corresponds to x -> pe, i.e., eps_h = 1 - m/(pe r) -> 0+).
# Compute exact Kretschmann scalar K = R_{abcd} R^{abcd} via orthonormal curvature 2-forms for
# ds^2 = -e^{2u} dt^2 + e^{2w} (dr^2 + r^2 dOmega^2)!
u_f = sp.Function("u")(r)
w_f = sp.Function("w")(r)
up = sp.diff(u_f, r)
upp = sp.diff(u_f, r, 2)
wp = sp.diff(w_f, r)
wpp = sp.diff(w_f, r, 2)

# Exact orthonormal Riemann components for ds^2 = -e^{2u} dt^2 + e^{2w}(dr^2 + r^2 dOmega^2):
# With indices lowered, R0101 = e^(-2w) (u'' + u'^2 - u'w') and
# R0202 = R0303, R1212 = R1313. Check the contraction on Schwarzschild.
R0101 = sp.exp(-2 * w_f) * (upp + up**2 - up * wp)
R0202 = sp.exp(-2 * w_f) * (up * (wp + 1 / r))
R1212 = -sp.exp(-2 * w_f) * (wpp + wp / r)
R2323 = -sp.exp(-2 * w_f) * (wp**2 + 2 * wp / r)
# Sum of squares of all independent orthonormal Riemann components (with symmetries: 4*(R0101^2 + 2*R0202^2 + 2*R1212^2 + R2323^2)):
K_expr = 4 * (R0101**2 + 2 * R0202**2 + 2 * R1212**2 + R2323**2)

# Verify on Schwarzschild: u = ln((1-m/(2r))/(1+m/(2r))), w = 2 ln(1+m/(2r))
# Compute rational derivatives directly (fast, zero log simplify hang!):
up_sch = sp.cancel(sp.diff(sp.log((1 - m / (2 * r)) / (1 + m / (2 * r))), r))
upp_sch = sp.cancel(sp.diff(up_sch, r))
wp_sch = sp.cancel(sp.diff(2 * sp.log(1 + m / (2 * r)), r))
wpp_sch = sp.cancel(sp.diff(wp_sch, r))
e_m2w_sch = 1 / (1 + m / (2 * r))**4
K_sch = sp.cancel(4 * e_m2w_sch**2 * (
    (upp_sch + up_sch**2 - up_sch * wp_sch)**2
    + 2 * (up_sch * (wp_sch + 1 / r))**2
    + 2 * (wpp_sch + wp_sch / r)**2
    + (wp_sch**2 + 2 * wp_sch / r)**2
))
R_areal_sch = r * (1 + m / (2 * r))**2
K_sch_expected = sp.cancel(48 * m**2 / R_areal_sch**6)
print("Schwarzschild Kretschmann check (K_computed - 48 m^2 / R^6):", sp.cancel(K_sch - K_sch_expected))
assert sp.cancel(K_sch - K_sch_expected) == 0

# Now evaluate K for general (pe, qe) as s1 = 1 - m/(pe r) -> 0+!
s1 = sp.Symbol("s1", positive=True)
# Exact rational derivatives of u_hs, w_hs:
# d/dr ln(1 - m/(pe r)) = m / (r*(pe*r - m))
# d/dr ln(1 + m/(qe r)) = -m / (r*(qe*r + m))
dln1 = m / (r * (pe * r - m))
dln2 = -m / (r * (qe * r + m))
up_hs = (pe / 2) * dln1 - (qe / 2) * dln2
upp_hs = sp.diff(up_hs, r)
wp_hs = (1 - pe / 2) * dln1 + (1 + qe / 2) * dln2
wpp_hs = sp.diff(wp_hs, r)

b01 = sp.cancel(((upp_hs + up_hs**2 - up_hs * wp_hs) * (1 - m / (pe * r))**2).subs(r, m / (pe * (1 - s1)))).subs(s1, 0)
b02 = sp.cancel(((up_hs * (wp_hs + 1 / r)) * (1 - m / (pe * r))**2).subs(r, m / (pe * (1 - s1)))).subs(s1, 0)
b12 = sp.cancel((-(wpp_hs + wp_hs / r) * (1 - m / (pe * r))**2).subs(r, m / (pe * (1 - s1)))).subs(s1, 0)
b23 = sp.cancel((-(wp_hs**2 + 2 * wp_hs / r) * (1 - m / (pe * r))**2).subs(r, m / (pe * (1 - s1)))).subs(s1, 0)

print("\nLeading singular coefficients of Riemann curvature brackets * (1 - m/(pe r))^2 at r -> m/pe:")
print(f"  e^(2w) R0101 * s1^2 -> {sp.factor(b01)}")
print(f"  e^(2w) R0202 * s1^2 -> {sp.factor(b02)}")
print(f"  e^(2w) R1212 * s1^2 -> {sp.factor(b12)}")
print(f"  e^(2w) R2323 * s1^2 -> {sp.factor(b23)}")
print(f"  And overall e^(-2w) scales as s1^(pe - 2) => Riemann scales as s1^(pe - 4)!")
print(f"  Therefore Kretschmann K scales as s1^(2*pe - 8) * [sum of squares of coefficients]!")

# Check sum of squares of the 4 leading coefficients (INCLUDING exact factor 4 in K_expr!):
K_lead_coeff = sp.factor(4 * (b01**2 + 2 * b02**2 + 2 * b12**2 + b23**2))
print(f"  Exact leading Kretschmann coeff (with factor 4): {K_lead_coeff}")
assert sp.cancel(K_lead_coeff - pe**4*(pe-2)**2*(7*pe**2-4*pe+12)/(4*m**4)) == 0
assert all(b.subs(pe, 2) == 0 for b in (b01, b02, b12, b23))
# Physical static exterior with -2 < dv < 0.
pe_dv = (4 * dv + 2 * sp.sqrt(4 - 6 * dv)) / (dv + 2)
qe_dv = (-4 * dv + 2 * sp.sqrt(4 - 6 * dv)) / (dv + 2)
print("\n  Exact pe(dv) and qe(dv) series around dv = 0:")
print("    pe(dv) =", sp.series(pe_dv, dv, 0, 3))
print("    qe(dv) =", sp.series(qe_dv, dv, 0, 3))
# Set s = sqrt(4 - 6 dv). On -2 < dv < 0 one has 2 < s < 4.
# p = 4(s+1)/(s+4) increases from 2 to 5/2 there.
s_root = sp.Symbol("s_root", positive=True)
p_root = sp.cancel(pe_dv.subs(dv, (4 - s_root**2)/6))
assert sp.cancel(p_root - 4*(s_root+1)/(s_root+4)) == 0
assert sp.limit(pe_dv, dv, -2, "+") == sp.Rational(5, 2)
assert sp.limit(qe_dv, dv, -2, "+") == sp.oo
print("    For -2 < dv < 0 on this static branch, 2 < pe < 5/2.")
print("    Both K and the areal radius diverge as r approaches m/pe from above.")
print("    As dv approaches -2 from above, pe tends to 5/2 and qe to infinity.")

print("\nThree-Observer shell law D - alpha:")
x = sp.Symbol("x", positive=True)
# ln A(x) = (pe/2) ln(1 - x/pe) - (qe/2) ln(1 + x/qe)
# d(ln A)/dx = -1/(2*(1 - x/pe)) - 1/(2*(1 + x/qe))
dlnA_dx = -sp.Rational(1, 2) / (1 - x / pe) - sp.Rational(1, 2) / (1 + x / qe)
dlnB_dx = -(1 - pe / 2) / (pe - x) + (1 + qe / 2) / (qe + x)
# Exact rational D(x) = 1 - x * d(ln B)/dx:
D_x = sp.cancel(1 - x * dlnB_dx)
# Taylor expansion of A(x) via A(0)=1, A'(0)=dlnA(0), A''(0)=dlnA'(0) + dlnA(0)^2:
a1 = dlnA_dx.subs(x, 0)
a2 = (sp.diff(dlnA_dx, x) + dlnA_dx**2).subs(x, 0) / 2
d1 = sp.diff(D_x, x).subs(x, 0)
d2 = sp.diff(D_x, x, 2).subs(x, 0) / 2

c1_DA = sp.cancel((d1 - a1).subs({pe: pe_dv, qe: qe_dv}))
c2_DA = sp.cancel((d2 - a2).subs({pe: pe_dv, qe: qe_dv}))
print(f"    Exact O(m/r)   coeff of (D - alpha): {sp.factor(c1_DA)}")
print(f"    Exact O(m^2/r^2) coeff of (D - alpha): {sp.factor(c2_DA)}")
print(f"    Series of c1_DA in dv: {sp.series(c1_DA, dv, 0, 3)}")
print(f"    Series of c2_DA in dv: {sp.series(c2_DA, dv, 0, 3)}")
assert sp.simplify(c1_DA - dv/(2*dv-1)) == 0
assert sp.simplify(c2_DA + dv*(4*dv-3)/(2*(2*dv-1)**2)) == 0
# Exact nonlinear D(x) - A(x) at TEGR (pe=2, qe=2):
A_tegr = (1 - x / 2) / (1 + x / 2)
DA_tegr = sp.cancel(D_x.subs({pe: 2, qe: 2}) - A_tegr)
print(f"    EXACT NONLINEAR (D - alpha) at TEGR (dv = 0): {DA_tegr}   (IDENTICALLY ZERO AT ALL RADII!!)")
assert DA_tegr == 0

# Null geodesics determine a critical impact parameter. Interpreting it
# as a shadow would require interior absorption and an imaging model.
print("\n  Geometric b_crit / (3 sqrt(3) m) on the static exterior:")
for dv_val, expected in [(0.0, 1.0), (-2.5e-5, 0.99999266), (-1e-3, 0.99970688),
                         (-0.05, 0.98662199), (-0.2, 0.95775678), (-0.5, 0.92567133)]:
    pe_v = (4 * dv_val + 2 * np.sqrt(4 - 6 * dv_val)) / (dv_val + 2)
    qe_v = (-4 * dv_val + 2 * np.sqrt(4 - 6 * dv_val)) / (dv_val + 2)
    # Solve 1/r + w'(r) - u'(r) = 0 with m = 1 -> x = 1/r in (0, pe_v):
    # ln(R/A) = -ln(x) + (1 - pe)*ln(1 - x/pe) + (1 + qe)*ln(1 + x/qe)
    # d/dx ln(R/A) = -1/x + (pe - 1)/(pe - x) + (qe + 1)/(qe + x) = 0
    def dlnb_dx(xv):
        return -1.0 / xv + (pe_v - 1.0) / (pe_v - xv) + (qe_v + 1.0) / (qe_v + xv)
    # Root in (0, pe_v):
    lo, hi = 1e-6, pe_v - 1e-9
    if dlnb_dx(lo) * dlnb_dx(hi) < 0:
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            if dlnb_dx(lo) * dlnb_dx(mid) <= 0:
                hi = mid
            else:
                lo = mid
        x_ph = 0.5 * (lo + hi)
        b_val = (1.0 / x_ph) * (1.0 - x_ph / pe_v)**(1.0 - pe_v) * (1.0 + x_ph / qe_v)**(1.0 + qe_v)
        b_ratio = b_val / (3.0 * np.sqrt(3.0))
        assert abs(dlnb_dx(x_ph)) < 1e-13 and 0 < x_ph < pe_v
        assert np.isclose(b_ratio, expected, rtol=0, atol=6e-9)
        print(f"    dv = {dv_val:9.2e} | pe = {pe_v:.6f} | x_ph = {x_ph:.6f} | b_crit/b_GR = {b_ratio:.8f}")
    else:
        raise AssertionError(f"No bracket for the expected photon orbit at dv={dv_val}")


# ==============================================================================
# 5.5 First variation of the boundary coupling with a radial boost.
# ==============================================================================
sep("5.5 CARTESIAN ISOTROPIC TETRAD WITH A TIME-DEPENDENT METRIC")

# This calculation uses S_B = integral e G B. The action with G B/2
# contributes half this variation. B_f denotes the spatial scale factor.
A_f = sp.Function("A")(t_s, r_s)
B_f = sp.Function("B")(t_s, r_s)
lam = sp.Function("lam")(t_s, r_s)
G_f = sp.Function("G")(t_s, r_s)
eps = sp.Symbol("eps")

# Test in 4D on the PROPER (good) Cartesian isotropic tetrad written in spherical coordinates
# (matching Theorem 4 and test4! Note: the unrotated spherical diagonal tetrad is a "bad" tetrad
# with nonzero flat-space torsion v^2 = (4 + cot^2 th)/r^2; see verify_radial_boost_and_tdiff.py).
th_s, ph_ang = sp.symbols("th ph_ang", positive=True)
ch = 1 + sp.Rational(1, 2) * eps**2 * lam**2
sh = eps * lam
R4_rot = sp.Matrix([
    [1, 0, 0, 0],
    [0, sp.sin(th_s) * sp.cos(ph_ang), sp.cos(th_s) * sp.cos(ph_ang), -sp.sin(ph_ang)],
    [0, sp.sin(th_s) * sp.sin(ph_ang), sp.cos(th_s) * sp.sin(ph_ang), sp.cos(ph_ang)],
    [0, sp.cos(th_s), -sp.sin(th_s), 0],
])
ep4_sph = sp.Matrix([
    [ch * A_f, sh * B_f, 0, 0],
    [sh * A_f, ch * B_f, 0, 0],
    [0, 0, B_f * r_s, 0],
    [0, 0, 0, B_f * r_s * sp.sin(th_s)]
])
ep4_sph_inv = sp.Matrix([
    [ch / A_f, -sh / A_f, 0, 0],
    [-sh / B_f, ch / B_f, 0, 0],
    [0, 0, 1 / (B_f * r_s), 0],
    [0, 0, 0, 1 / (B_f * r_s * sp.sin(th_s))]
])
ep4 = R4_rot * ep4_sph
ep4_inv = ep4_sph_inv * R4_rot.T
det_ep4 = A_f * B_f**3 * r_s**2 * sp.sin(th_s)
gp4_inv = sp.diag(-1 / A_f**2, 1 / B_f**2, 1 / (B_f**2 * r_s**2), 1 / (B_f**2 * r_s**2 * sp.sin(th_s)**2))
coords4 = [t_s, r_s, th_s, ph_ang]

e0_4 = ep4.subs(eps, 0); e1_4 = sp.diff(ep4, eps).subs(eps, 0)
ei0_4 = ep4_inv.subs(eps, 0); ei1_4 = sp.diff(ep4_inv, eps).subs(eps, 0)
T0_4 = [[[sp.diff(e0_4[a, n], coords4[m]) - sp.diff(e0_4[a, m], coords4[n]) for n in range(4)] for m in range(4)] for a in range(4)]
T1_4 = [[[sp.diff(e1_4[a, n], coords4[m]) - sp.diff(e1_4[a, m], coords4[n]) for n in range(4)] for m in range(4)] for a in range(4)]
vp1_lo = [sp.trigsimp(sp.expand(sum(ei0_4[m, a] * T1_4[a][m][n] + ei1_4[m, a] * T0_4[a][m][n]
                                    for a in range(4) for m in range(4)))) for n in range(4)]
eB_1 = sp.trigsimp(sp.expand(2 * sum(sp.diff(det_ep4 * gp4_inv[n, n] * vp1_lo[n], coords4[n]) for n in range(4)) / sp.sin(th_s)))

print("Exact 4D Local Lorentz boost of (e*B)/sin(th) on PROPER Cartesian isotropic tetrad:")
print("  O(eps^1) delta_1(e*B) =", sp.factor(eB_1))
L_B1 = G_f * eB_1
lam_t = sp.diff(lam, t_s); lam_r = sp.diff(lam, r_s)
lam_tt = sp.diff(lam, t_s, 2); lam_tr = sp.diff(lam, t_s, r_s); lam_rr = sp.diff(lam, r_s, 2)
EL_lam = sp.factor(sp.cancel(
    sp.diff(L_B1, lam)
    - sp.diff(sp.diff(L_B1, lam_t), t_s) - sp.diff(sp.diff(L_B1, lam_r), r_s)
    + sp.diff(sp.diff(L_B1, lam_tt), t_s, 2) + sp.diff(sp.diff(L_B1, lam_tr), t_s, r_s) + sp.diff(sp.diff(L_B1, lam_rr), r_s, 2)
))
expected_EL = 2*r_s**2 * (sp.diff(B_f**2, t_s)*sp.diff(G_f, r_s)
                            - sp.diff(B_f**2, r_s)*sp.diff(G_f, t_s))
assert sp.simplify(EL_lam - expected_EL) == 0
dynamic_probe = EL_lam.subs({B_f: 1 + t_s, G_f: r_s}).doit()
assert sp.expand(dynamic_probe - 4*r_s**2*(1 + t_s)) == 0
static_EL = EL_lam.subs(sp.diff(B_f, t_s), 0)
assert sp.simplify(static_EL + 2*r_s**2*sp.diff(B_f**2, r_s)*sp.diff(G_f, t_s)) == 0
assert EL_lam.subs({sp.diff(B_f, r_s): 0, sp.diff(G_f, r_s): 0}) == 0
assert sp.simplify(EL_lam.subs(G_f, B_f**2).doit()) == 0
print("  Radial variation of integral e G B, divided by sin(theta):", EL_lam)
print("  For static B, the unboosted coframe fails when B' and d_t G are nonzero.")
print("  For G = B^2 the two terms cancel. This checks only the radial equation.")


# ==============================================================================
# 5.6 OPERATIONAL MILLIMETER/CLOCK SCALING READOUT OF THE UNIQUE COFRAME SOLUTION
# ==============================================================================
sep("5.6 EXACT THREE-OBSERVER MILLIMETER/CLOCK READOUT FROM COFRAME ELASTICITY")

# At the unique ghost-free, LLI, smooth-horizon elastic lock (ct, cv, ca) = (2/3, -2/3, 3/2):
# Isotropic coframe: e^0 = A(r) dt, e^i = B(r) dx^i
#   A(r) = (1 - m/(2r)) / (1 + m/(2r)),   B(r) = (1 + m/(2r))^2
# Operational readings:
#   1) Proper clock tick dtau = A(r) dt   ->  remote observer sees local clock slowed by A(r)
#   2) Proper ruler length dl = B(r) dx   ->  1 mm of local proper ruler spans dx_iso = (1 mm) / B(r)
#   3) Coordinate speed of light: c_coord = A(r) / B(r) = 1 / n_iso(r)
#   4) Proper circumference of shell at r: C = 2 pi R, where R = r * B(r)
#   5) Proper radial interval between shells R and R+dR: dL_rad = B dr = dR / D(R) = dR / alpha(R),
#      where alpha(R) = sqrt(1 - 2m/R) == A(r) identically!
r_iso = sp.Symbol("r_iso", positive=True)
A_iso = (1 - m / (2 * r_iso)) / (1 + m / (2 * r_iso))
B_iso = (1 + m / (2 * r_iso))**2
R_iso = r_iso * B_iso
alpha_of_R = sp.sqrt(1 - 2 * m / R_iso)
# Verify A_iso == alpha_of_R for r_iso > m/2:
check_alpha = sp.simplify((A_iso**2 - (1 - 2 * m / R_iso)))
# Verify radial ruler compression D = (dR/dr_iso)/B_iso == A_iso identically:
D_iso = sp.simplify(sp.diff(R_iso, r_iso) / B_iso)
check_D = sp.simplify(D_iso - A_iso)
# Verify local measured speed of light by internal clock & ruler:
# c_local = (B dr_iso) / (A dt) along null ray (-A^2 dt^2 + B^2 dr_iso^2 = 0) == 1 identically!
# Verify optical refractive index n_iso = B / A = 1 + 2m/r + ...
n_iso = sp.simplify(B_iso / A_iso)
print("Clock and radial ruler factors on the Schwarzschild exterior:")
print(f"  Check A(r)^2 - (1 - 2m/R) = {check_alpha}  (EXACT)")
print(f"  Check D(r) - A(r)         = {check_D}      (EXACT: radial ruler contraction == clock slowing!)")
print(f"  Isotropic refractive index n_iso(r) = B/A = {n_iso}")
print(f"  Weak-field expansion n_iso(r)       = {sp.series(n_iso, m, 0, 3)}")
print(f"  Weak-field clock rate A(r)          = {sp.series(A_iso, m, 0, 3)}")
print(f"  Weak-field ruler factor B(r)        = {sp.series(B_iso, m, 0, 3)}")
assert check_alpha == 0 and check_D == 0

# Compare the shell factor for an exponential metric with B = 1/A.
A_conf = sp.exp(-m/r_iso)
B_conf = 1/A_conf
D_conf = sp.simplify(sp.diff(r_iso*B_conf, r_iso)/B_conf)
assert sp.simplify(D_conf - (1 - m/r_iso)) == 0
assert sp.simplify(sp.diff(D_conf - A_conf, m, 2).subs(m, 0) + 1/r_iso**2) == 0
print("Exponential example, D - alpha =", sp.series(D_conf - A_conf, m, 0, 3))
print("\nAll test5 checks passed on their stated domains.")
