"""Module 12. Symbolic checks of the coframe action, source response and v6 vacuum.

The orientation test varies the pure tetrad in Weitzenboeck gauge. Perturbative
Fourier reductions use nonzero spatial wave number. The static spherical
singularity test is restricted to the specified diagonal branch. See audit.md
for assumptions, literature, numerical tolerances and open problems.
"""

import sympy as sp
import numpy as np

if not __debug__:
    raise RuntimeError("Run without -O so that all verification checks are active.")

eta = sp.diag(-1, 1, 1, 1)


def levi_civita(i, j, l, m):
    idx = [i, j, l, m]
    if len(set(idx)) < 4:
        return 0
    inv = sum(1 for p in range(4) for r in range(p + 1, 4) if idx[p] > idx[r])
    return -1 if (inv % 2) else 1


def banner(title):
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


# ------------------------------------------------------------------------------
# THEOREM 1: INTEGRABLE CRYSTAL NO-GO
# ------------------------------------------------------------------------------
banner("THEOREM 1: INTEGRABLE DISLOCATION-FREE CRYSTAL NO-GO")
t_s, r_s = sp.symbols("t r", real=True)
# For invertible dX a constant linear change of coordinates sets dX = I at
# any chosen point. Retain arbitrary symmetric second and third jets there.
indices = range(4)


def jet(a, *args):
    return sp.Symbol("X%d_" % a + "".join(map(str, sorted(args))))


def dg(i, j, p):
    return eta[j, j] * jet(j, i, p) + eta[i, i] * jet(i, j, p)


def ddg(i, j, p, q):
    return (eta[j, j] * jet(j, i, p, q) + eta[i, i] * jet(i, j, p, q)
            + sum(eta[a, a] * (jet(a, i, p)*jet(a, j, q)
                               + jet(a, i, q)*jet(a, j, p)) for a in indices))


# Differentiate the Levi-Civita connection before evaluating at dX = I.
# The second term is the derivative of the inverse metric.
def dgamma(i, j, k, p):
    return eta[i, i] * ((ddg(i, k, j, p) + ddg(i, j, k, p) - ddg(j, k, i, p))/2
                        - sum(dg(i, a, p)*jet(a, j, k) for a in indices))


for i in indices:
    for j in indices:
        for m in indices:
            assert jet(i, j, m) == jet(i, m, j)
            assert eta[i, i]*(dg(i, m, j) + dg(i, j, m) - dg(j, m, i))/2 == jet(i, j, m)
            for n in range(m+1, 4):  # antisymmetric pair
                curvature = dgamma(i, n, j, m) - dgamma(i, m, j, n) + sum(
                    jet(i, m, a)*jet(a, n, j) - jet(i, n, a)*jet(a, m, j)
                    for a in indices)
                assert sp.expand(curvature) == 0
print("  [PASS] Integrable, invertible 4D coframe has zero torsion and curvature.")


# ------------------------------------------------------------------------------
# THEOREM 2: IRREDUCIBLE 4D COFRAME STRAIN & LLI UNIQUENESS
# ------------------------------------------------------------------------------
banner("THEOREM 2: IRREDUCIBLE COFRAME STRAIN & LLI UNIQUENESS (4 : -4 : 9)")
# Keep all 24 independent components symbolic at an orthonormal point.
T_free = [[[sp.Integer(0)] * 4 for _ in range(4)] for _ in range(4)]
for l in range(4):
    for m in range(4):
        for n in range(m + 1, 4):
            val = sp.Symbol(f"T{l}{m}{n}")
            T_free[l][m][n] = val
            T_free[l][n][m] = -val

v_r = [sum(eta[a, a] * T_free[a][a][m] for a in range(4)) for m in range(4)]
a_r = [sp.Rational(1, 6) * sum(
    levi_civita(m, n, r, s) * eta[n, n] * eta[r, r] * eta[s, s] * T_free[n][r][s]
    for n in range(4) for r in range(4) for s in range(4)
) for m in range(4)]
t_r = [[[sp.Rational(1, 2) * (T_free[l][m][n] + T_free[m][l][n])
         + sp.Rational(1, 6) * (eta[n, l] * v_r[m] + eta[n, m] * v_r[l])
         - sp.Rational(1, 3) * eta[l, m] * v_r[n]
         for n in range(4)] for m in range(4)] for l in range(4)]

I1_r = sum(eta[l, l] * eta[m, m] * eta[n, n] * T_free[l][m][n]**2 for l in range(4) for m in range(4) for n in range(4))
I2_r = sum(eta[l, l] * eta[m, m] * eta[n, n] * T_free[l][m][n] * T_free[m][l][n] for l in range(4) for m in range(4) for n in range(4))
I3_r = sum(eta[m, m] * v_r[m]**2 for m in range(4))
t2_r = sum(eta[l, l] * eta[m, m] * eta[n, n] * t_r[l][m][n]**2 for l in range(4) for m in range(4) for n in range(4))
a2_r = sum(eta[m, m] * a_r[m]**2 for m in range(4))
T_TEGR_r = sp.Rational(1, 4) * I1_r + sp.Rational(1, 2) * I2_r - I3_r

assert sp.expand(t2_r - (I1_r + I2_r - I3_r)/2) == 0
assert sp.expand(a2_r + (I1_r - 2*I2_r)/18) == 0
assert sp.expand(T_TEGR_r - (4*t2_r - 4*I3_r + 9*a2_r)/6) == 0
print("  [PASS] Exact algebraic identities verified: a^2 = -(1/18)(I1 - 2 I2),")
print("         T_TEGR = (2/3) t^2 - (2/3) v^2 + (3/2) a^2  (ratio ct:cv:ca = 4:-4:9).")

# Linearized LLI uniqueness test across all 16 components
w, k, dv, da = sp.symbols("w k dv da", real=True)
ct = sp.Rational(2, 3)
cv = -sp.Rational(2, 3) + dv
ca = sp.Rational(3, 2) + da
q = [-w, sp.Integer(0), sp.Integer(0), k]

s_vars = {}
b_vars = {}
for a in range(4):
    for b in range(a, 4):
        s_vars[(a, b)] = s_vars[(b, a)] = sp.Symbol(f"s{a}{b}")
for a in range(4):
    b_vars[(a, a)] = sp.Integer(0)
    for b in range(a + 1, 4):
        b_vars[(a, b)] = sp.Symbol(f"b{a}{b}")
        b_vars[(b, a)] = -b_vars[(a, b)]

h_lo = [[s_vars[(a, b)] + b_vars[(a, b)] for b in range(4)] for a in range(4)]
Tq = [[[q[m] * h_lo[a][n] - q[n] * h_lo[a][m] for n in range(4)] for m in range(4)] for a in range(4)]
vq = [sum(eta[a, a] * Tq[a][a][m] for a in range(4)) for m in range(4)]
I1q = sum(eta[l, l] * eta[m, m] * eta[n, n] * Tq[l][m][n]**2 for l in range(4) for m in range(4) for n in range(4))
I2q = sum(eta[l, l] * eta[m, m] * eta[n, n] * Tq[l][m][n] * Tq[m][l][n] for l in range(4) for m in range(4) for n in range(4))
I3q = sum(eta[m, m] * vq[m]**2 for m in range(4))
t2q = sp.Rational(1, 2) * (I1q + I2q - I3q)
a2q = -sp.Rational(1, 18) * (I1q - 2 * I2q)
L_ngr = sp.expand(-sp.Rational(1, 2) * (ct * t2q + cv * I3q + ca * a2q))

b_pos = [b_vars[(a, b)] for a in range(4) for b in range(a + 1, 4)]
for bv in b_pos:
    assert sp.simplify(sp.diff(L_ngr, bv).subs({dv: 0, da: 0})) == 0
assert sp.simplify(sp.diff(L_ngr, b_vars[(1, 2)], 2) / 2 - (-sp.Rational(2, 9) * da * (w**2 - k**2))) == 0
assert sp.simplify(sp.diff(L_ngr, b_vars[(0, 3)], 2) / 2 - (-sp.Rational(1, 2) * dv * (w**2 - k**2))) == 0
print("  [PASS] Quadratic orientation equations vanish for arbitrary modes iff dv=da=0.")


# ------------------------------------------------------------------------------
# THEOREM 3: SPECTRUM, GHOST-FREE BRANCHES, VECTOR CONSTRAINTS & FRAME DRAGGING
# ------------------------------------------------------------------------------
banner("THEOREM 3: LINEAR SPECTRUM, VECTOR CONSTRAINTS, & ROTATING SOURCE")
all_pos = ([s_vars[(a, b)] for a in range(4) for b in range(a, 4)] + b_pos)

# 3A: Tensor sector (hp = (s11-s22)/2, hx = s12)
hp, hx, str_ = sp.symbols("hp hx str", real=True)
# Check the full quadratic form before imposing any gauge choice.
sectors = [[hp, hx], [b_vars[1, 2]],
           [s_vars[0, 0], s_vars[0, 3], s_vars[3, 3], str_, b_vars[0, 3]]]
for i in (1, 2):
    sectors.append([s_vars[0, i], b_vars[0, i], s_vars[i, 3], b_vars[i, 3]])
L_svt = L_ngr.subs({s_vars[1, 1]: str_ + hp, s_vars[2, 2]: str_ - hp, s_vars[1, 2]: hx})
modes = set().union(*sectors)
assert len(modes) == 16
assert sp.expand(L_svt - sum(L_svt.subs({v: 0 for v in modes.difference(block)})
                             for block in sectors)) == 0
tens_subs = {v: 0 for v in all_pos}
tens_subs[s_vars[(1, 1)]] = hp
tens_subs[s_vars[(2, 2)]] = -hp
tens_subs[s_vars[(1, 2)]] = hx
L_tens = sp.factor(L_ngr.subs(tens_subs))
assert sp.simplify(L_tens - (w**2 - k**2) * (hp**2 + hx**2)) == 0
print(f"  [PASS] Tensor sector: L_tens = {L_tens}  (EXACT c_T = c, healthy for all dv, da!)")

# 3B: Axial sector (b12)
ax_subs = {v: 0 for v in all_pos if v != b_vars[(1, 2)]}
L_ax = sp.factor(L_ngr.subs(ax_subs))
assert sp.simplify(L_ax - (-sp.Rational(2, 9) * da * (w**2 - k**2) * b_vars[(1, 2)]**2)) == 0
print(f"  [PASS] Axial sector:  L_ax   = {L_ax}  (positive for da < 0, absent at da = 0)")

# 3C: Scalar sector at da = 0 (s00, s03, s33, str, b03; fix diffeo gauge s03 = s33 = 0)
sc_subs = {v: 0 for v in all_pos}
sc_subs[s_vars[(0, 0)]] = s_vars[(0, 0)]
sc_subs[s_vars[(1, 1)]] = str_
sc_subs[s_vars[(2, 2)]] = str_
sc_subs[b_vars[(0, 3)]] = b_vars[(0, 3)]
L_sc = sp.expand(L_ngr.subs(sc_subs).subs(da, 0))
sol_sc_aux = sp.solve([sp.diff(L_sc, s_vars[(0, 0)]), sp.diff(L_sc, b_vars[(0, 3)])],
                      [s_vars[(0, 0)], b_vars[(0, 3)]])
L_sc_red = sp.factor(sp.expand(L_sc.subs(sol_sc_aux)))
assert sp.simplify(L_sc_red - ((3 * dv - 2) / dv) * (w**2 - k**2) * str_**2) == 0
print(f"  [PASS] Scalar sector (da=0): L_sc_red = {L_sc_red}  (positive for dv < 0 or dv > 2/3)")

# 3D: Vector sector (gauge h13 = 0; eliminate non-dynamical h10)
h01, h10, h31 = sp.symbols("h01 h10 h31", real=True)
vec_subs = {v: 0 for v in all_pos}
vec_subs[s_vars[(0, 1)]] = (h01 + h10) / 2
vec_subs[b_vars[(0, 1)]] = (h01 - h10) / 2
vec_subs[s_vars[(1, 3)]] = h31 / 2
vec_subs[b_vars[(1, 3)]] = -h31 / 2
L_vec_h = sp.expand(L_ngr.subs(vec_subs))
# x=h01, y=h31, z=h10. This first-derivative action differs from other
# representatives by a divergence. Check its full Fourier form before reduction.
dx, dy, Xz, Yz, Zz = sp.symbols("dot_x dot_y x_z y_z z_z", real=True)
px, py = sp.symbols("p_x p_y", real=True)
L_real = -dv*(dx-Yz)**2/2 + (Xz-dy+Zz)**2/4 - da*(Xz-dy-Zz)**2/18
fourier = {dx: -w*h01, dy: -w*h31, Xz: k*h01, Yz: k*h31, Zz: k*h10}
assert sp.expand(L_real.subs(fourier) - L_vec_h) == 0
# k != 0 and da != 9/2. Varying z sets dL/dZz=0 for each nonzero spatial mode.
assert sp.simplify(sp.diff(L_real, Zz, 2) - (9-2*da)/18) == 0
Zsol = sp.solve(sp.diff(L_real, Zz), Zz)[0]
L_red = sp.factor(L_real.subs(Zz, Zsol))
L_vec_red = L_red.subs(fourier)
det_vr = sp.factor(sp.hessian(L_vec_red, [h01, h31]).det())
assert sp.cancel(det_vr + 4*da*dv*(w**2-k**2)**2/(2*da-9)) == 0
# Each rank-one action has a multiplier enforcing zero momentum at k != 0.
assert sp.cancel(L_red.subs(dv, 0) - 2*da*(dy-Xz)**2/(2*da-9)) == 0
assert sp.cancel(L_red.subs(da, 0) + dv*(dx-Yz)**2/2) == 0
assert sp.cancel(L_red.diff(Xz).subs(dv, 0) + L_red.diff(dy).subs(dv, 0)) == 0
assert sp.cancel(L_red.diff(Yz).subs(da, 0) + L_red.diff(dx).subs(da, 0)) == 0

# For da*dv != 0 do the Legendre transform and check each real spatial block.
velocities = sp.solve([L_red.diff(dx)-px, L_red.diff(dy)-py], [dx, dy])
H = sp.cancel((px*dx + py*dy - L_red).subs(velocities))
assert sp.cancel(H - (-px**2/(2*dv) + px*Yz + (2*da-9)*py**2/(8*da) + py*Xz)) == 0

# At da=9/2, z is a multiplier. Its derivative fixes py directly.
L_exception = sp.expand(L_real.subs(da, sp.Rational(9, 2)))
assert sp.expand(L_exception + dv*(dx-Yz)**2/2 - Zz*(Xz-dy)) == 0
assert L_exception.diff(Zz) == Xz-dy and L_exception.diff(dy) == -Zz
assert L_exception.subs(dv, 0) == sp.expand(Zz*(Xz-dy))
H_exception = sp.expand((px*dx + py*dy - L_exception).subs(
    {dx: Yz-px/dv, Zz: -py}))
assert sp.expand(H_exception + px**2/(2*dv) - px*Yz - py*Xz) == 0
for energy in (H, H_exception):
    for pair in ([px, Yz], [py, Xz]):
        assert (sp.hessian(energy, pair)/2).det() == -sp.Rational(1, 4)
print("  [PASS] Nonzero spatial modes, da*dv != 0. Both vector energy blocks")
print("         are indefinite, including the constrained case da=9/2.")

# Stationary transverse source. With g=eta+2s, J=-2*T_01(physical)/M_Pl^2.
J, rho_s = sp.symbols("J rho_s", real=True)
s01, b01 = s_vars[0, 1], b_vars[0, 1]
L_gm = L_ngr.subs({v: 0 for v in all_pos if v not in (s01, b01)}).subs(w, 0) + s01*J
assert sp.expand(L_gm - (k**2*(s01**2-2*da*b01**2/9) + J*s01)) == 0
gm_eq = [L_gm.diff(v) for v in (s01, b01)]
assert sp.linsolve(gm_eq, (s01, b01)) == sp.FiniteSet((-J/(2*k**2), 0))
assert sp.linsolve([eq.subs(da, 0) for eq in gm_eq], (s01, b01)) == sp.FiniteSet(
    (-J/(2*k**2), b01))
# Compare at measured Newton's constant. rho_s=rho_phys/M_Pl^2.
s00 = s_vars[0, 0]
L_static = L_sc.subs({w: 0, b_vars[0, 3]: 0}) + s00*rho_s
newton_eq = [L_static.diff(v) for v in (s00, str_)]
potentials = sp.solve(newton_eq, [s00, str_])
G_ratio = sp.cancel(potentials[s00]/potentials[s00].subs(dv, 0))
gamma_N = sp.cancel(potentials[str_]/potentials[s00])
assert sp.cancel(G_ratio - 2*(2*dv-1)/(3*dv-2)) == 0
assert sp.cancel(1/G_ratio - (1+gamma_N)/2) == 0
assert G_ratio.subs(dv, 0) == 1 and 1/G_ratio.subs(dv, -1) == sp.Rational(5, 6)
assert potentials[s00].subs(dv, sp.Rational(1, 2)) == 0
print("  [PASS] Stationary metric response at fixed measured G_N is (1+gamma)/2 of GR.")
print("         At da=0 the stationary b01 equation is identically zero.")


# ------------------------------------------------------------------------------
# THEOREM 4: EXACT NONLINEAR SPHERICAL SOLUTION, PPN, SINGULARITY & SHELL LAW
# ------------------------------------------------------------------------------
banner("THEOREM 4: HAYASHI-SHIRAFUJI SOLUTION, PPN, STATIC CURVATURE, & D - alpha")
r, m = sp.symbols("r m", positive=True)
pe, qe = sp.symbols("pe qe", positive=True)
pe_dv = (4 * dv + 2 * sp.sqrt(4 - 6 * dv)) / (dv + 2)
qe_dv = (-4 * dv + 2 * sp.sqrt(4 - 6 * dv)) / (dv + 2)

# Verify exact nonlinear Euler-Lagrange equations in log variables u = ln A, wb = ln B:
# L_rad = r^2 * e^{u + wb} * [ -((2/3)(u'-wb')^2 + (-2/3 + dv)(u' + 2 wb')^2) ] (up to overall const)
# Recall from test2: Q = 2 u' wb' + wb'^2 - (dv/2)(u' + 2 wb')^2 (factor 2 cancels overall!)
u_f = sp.Function("u")(r)
wb_f = sp.Function("wb")(r)
up, wbp = sp.diff(u_f, r), sp.diff(wb_f, r)
# Exact reduced radial Lagrangian density L_r = -(1/2) e * (ct t^2 + cv v^2)
# Cartesian isotropic tetrad at (r,0,0). Strip a common factor 1/B from
# every component of the orthonormal torsion before forming invariants.
# Nonzero d_1 e^0_0 = u' e^u, d_1 e^2_2 = wb' e^{wb}, d_1 e^3_3 = wb' e^{wb}.
# Orthonormal T_{a b c} = e_b^m e_c^n (d_m e_{a n} - d_n e_{a m}):
#   T_{0 1 0} = e^{-wb} e^{-u} (d_1(-e^u)) = -u' e^{-wb}  (since e_{0 0} = eta_{00} e^0_0 = -e^u)
#   T_{0 0 1} = +u' e^{-wb}
#   T_{2 1 2} = e^{-wb} e^{-wb} (wb' e^{wb}) = +wb' e^{-wb},  T_{2 2 1} = -wb' e^{-wb}
#   T_{3 1 3} = +wb' e^{-wb},                                 T_{3 3 1} = -wb' e^{-wb}
Tiso = [[[sp.Integer(0)] * 4 for _ in range(4)] for _ in range(4)]
Tiso[0][1][0] = -up;  Tiso[0][0][1] = up
Tiso[2][1][2] = wbp;  Tiso[2][2][1] = -wbp
Tiso[3][1][3] = wbp;  Tiso[3][3][1] = -wbp
viso = [sum(eta[a, a] * Tiso[a][a][m] for a in range(4)) for m in range(4)]
I1iso = sum(eta[l, l] * eta[m, m] * eta[n, n] * Tiso[l][m][n]**2 for l in range(4) for m in range(4) for n in range(4))
I2iso = sum(eta[l, l] * eta[m, m] * eta[n, n] * Tiso[l][m][n] * Tiso[m][l][n] for l in range(4) for m in range(4) for n in range(4))
I3iso = sum(eta[m, m] * viso[m]**2 for m in range(4))
t2iso = sp.expand(sp.Rational(1, 2) * (I1iso + I2iso - I3iso))
assert sp.simplify(t2iso - (up - wbp)**2) == 0
assert sp.simplify(I3iso - (up + 2 * wbp)**2) == 0
Q_iso = sp.expand(-sp.Rational(1, 2) * (ct * t2iso + cv * I3iso))
# For L = r^2 * exp(u + wb) * Q(u', wb'), exact EOM divided by exp(u + wb) has ZERO exponentials:
#   E_u  = r^2 * Q - d/dr(r^2 * dQ/du') - r^2 * (u' + wb') * dQ/du'
#   E_wb = r^2 * Q - d/dr(r^2 * dQ/dwb') - r^2 * (u' + wb') * dQ/dwb'
dQ_du = sp.diff(Q_iso, up)
dQ_dwb = sp.diff(Q_iso, wbp)
Eu = sp.expand(r**2 * Q_iso - sp.diff(r**2 * dQ_du, r) - r**2 * (up + wbp) * dQ_du)
Ewb = sp.expand(r**2 * Q_iso - sp.diff(r**2 * dQ_dwb, r) - r**2 * (up + wbp) * dQ_dwb)

# Substitute Hayashi-Shirafuji solution derivatives directly (rational!):
dln1 = m / (r * (pe * r - m))
dln2 = -m / (r * (qe * r + m))
up_hs = (pe / 2) * dln1 - (qe / 2) * dln2
wbp_hs = (1 - pe / 2) * dln1 + (1 + qe / 2) * dln2
hs_subs = {
    sp.diff(u_f, r, 2): sp.diff(up_hs, r),
    sp.diff(wb_f, r, 2): sp.diff(wbp_hs, r),
    up: up_hs,
    wbp: wbp_hs,
}
# Substitute rational parameterization dv = (4 - s_rt^2)/6 (so sqrt(4 - 6*dv) == s_rt > 0!)
# Clear denominator r^2 * (pe*r - m)^2 * (qe*r + m)^2 first so everything is a fast pure polynomial!
denom_hs = r**2 * (pe * r - m)**2 * (qe * r + m)**2
Eu_poly = sp.expand(sp.together(Eu.subs(hs_subs)) * denom_hs)
Ewb_poly = sp.expand(sp.together(Ewb.subs(hs_subs)) * denom_hs)
s_rt = sp.Symbol("s_rt", positive=True)
dv_of_s = (4 - s_rt**2) / 6
pe_of_s = sp.cancel((4 * dv_of_s + 2 * s_rt) / (dv_of_s + 2))
qe_of_s = sp.cancel((-4 * dv_of_s + 2 * s_rt) / (dv_of_s + 2))
Eu_hs = sp.expand(sp.together(Eu_poly.subs({dv: dv_of_s, pe: pe_of_s, qe: qe_of_s})))
Ewb_hs = sp.expand(sp.together(Ewb_poly.subs({dv: dv_of_s, pe: pe_of_s, qe: qe_of_s})))
assert Eu_hs == 0 and Ewb_hs == 0
print("  [PASS] Exact nonlinear Hayashi-Shirafuji EOM check: E_u == 0 AND E_wb == 0 identically!")

# Exact PPN (gamma, beta) from asymptotic series of A^2 and B^2 in x = m/r:
x = sp.Symbol("x", positive=True)
dlnA_dx = -sp.Rational(1, 2) / (1 - x / pe) - sp.Rational(1, 2) / (1 + x / qe)
dlnB_dx = -(1 - pe / 2) / (pe - x) + (1 + qe / 2) / (qe + x)
c1_A = dlnA_dx.subs(x, 0)
c2_A = sp.diff(dlnA_dx, x).subs(x, 0) / 2
c1_B = dlnB_dx.subs(x, 0)
gamma_s = sp.cancel(c1_B.subs({pe: pe_of_s, qe: qe_of_s}))
beta_s = sp.cancel((c2_A + c1_A**2).subs({pe: pe_of_s, qe: qe_of_s}))
assert sp.cancel(gamma_s - (dv_of_s - 1) / (2 * dv_of_s - 1)) == 0
assert sp.cancel(beta_s - (7 * dv_of_s - 4) / (4 * (2 * dv_of_s - 1))) == 0
assert sp.cancel(gamma_s-gamma_N.subs(dv, dv_of_s)) == 0
print("  [PASS] Spherical weak-field gamma agrees with the sourced linear solution.")

# Bertotti et al. (2003), gamma-1=(2.1 +/- 2.3)*1e-5. Diagnostic lower edge
# at two reported uncertainties on the long-range, unscreened negative branch.
d_gamma = (2*sp.Rational(23, 10)-sp.Rational(21, 10))/100000
d_edge = sp.cancel(d_gamma/(1-2*d_gamma))
assert d_gamma == sp.Rational(1, 40000) and d_edge == sp.Rational(1, 39998)
assert sp.cancel(gamma_N.subs(dv, -d_edge) - 1 + d_gamma) == 0
print(f"  [DIAGNOSTIC] Lower edge at two quoted uncertainties gives |dv| = {float(d_edge):.8g}, "
      f"|xi| = {float(sp.sqrt(d_edge)):.8g} on the massless zero-charge branch.")

# Exact Kretschmann singularity theorem at r -> m/pe (INCLUDING exact factor 4 in K = 4*(R01^2 + 2 R02^2 + 2 R12^2 + R23^2)!):
s1 = sp.Symbol("s1", positive=True)
upp_hs = sp.diff(up_hs, r)
wbpp_hs = sp.diff(wbp_hs, r)
b01 = sp.cancel(((upp_hs + up_hs**2 - up_hs * wbp_hs) * (1 - m / (pe * r))**2).subs(r, m / (pe * (1 - s1)))).subs(s1, 0)
b02 = sp.cancel(((up_hs * (wbp_hs + 1 / r)) * (1 - m / (pe * r))**2).subs(r, m / (pe * (1 - s1)))).subs(s1, 0)
b12 = sp.cancel((-(wbpp_hs + wbp_hs / r) * (1 - m / (pe * r))**2).subs(r, m / (pe * (1 - s1)))).subs(s1, 0)
b23 = sp.cancel((-(wbp_hs**2 + 2 * wbp_hs / r) * (1 - m / (pe * r))**2).subs(r, m / (pe * (1 - s1)))).subs(s1, 0)
K_lead = sp.factor(4 * (b01**2 + 2 * b02**2 + 2 * b12**2 + b23**2))
assert sp.simplify(K_lead - pe**4 * (pe - 2)**2 * (7 * pe**2 - 4 * pe + 12) / (4 * m**4)) == 0
# Numerical cross-check of full exact Kretschmann vs asymptotic formula at 4 values of dv:
f_K_num = sp.lambdify((r, m, pe, qe), 4 * (
    (upp_hs + up_hs**2 - up_hs * wbp_hs)**2 + 2 * (up_hs * (wbp_hs + 1 / r))**2
    + 2 * (-(wbpp_hs + wbp_hs / r))**2 + (-(wbp_hs**2 + 2 * wbp_hs / r))**2
), "numpy")
K_residuals = []
for dv_v in (-1e-3, -0.05, -0.2, -0.5):
    m_v = 1.3
    pe_v = (4 * dv_v + 2 * np.sqrt(4 - 6 * dv_v)) / (dv_v + 2)
    qe_v = (-4 * dv_v + 2 * np.sqrt(4 - 6 * dv_v)) / (dv_v + 2)
    s1_v = 1e-5
    r_v = m_v / (pe_v * (1.0 - s1_v))
    B_v = (s1_v**(1.0 - pe_v / 2.0)) * ((1.0 + m_v / (qe_v * r_v))**(1.0 + qe_v / 2.0))
    K_ex = (B_v**(-4.0)) * f_K_num(r_v, m_v, pe_v, qe_v)
    K_as = (s1_v**(2 * pe_v - 8)) * (pe_v**4 * (pe_v - 2)**2 * (7 * pe_v**2 - 4 * pe_v + 12) / (4.0 * m_v**4)) * ((1.0 + pe_v / qe_v)**(-2.0 * (2.0 + qe_v)))
    K_residuals.append(abs(K_ex / K_as - 1.0))
assert np.isfinite(K_residuals).all() and max(K_residuals) < 1e-5
print(f"  [PASS] Static diagonal branch, -2 < dv < 0. Maximum relative residual "
      f"at four samples, s1=1e-5, is {max(K_residuals):.4g}.")

# Exact Three-Observer shell defect D - alpha:
D_x = sp.cancel(1 - x * dlnB_dx)
c1_DA_s = sp.cancel((sp.diff(D_x, x).subs(x, 0) - c1_A).subs({pe: pe_of_s, qe: qe_of_s}))
assert sp.cancel(c1_DA_s - dv_of_s / (2 * dv_of_s - 1)) == 0
assert sp.cancel(D_x.subs({pe: 2, qe: 2}) - (1 - x / 2) / (1 + x / 2)) == 0
c2_DA = (D_x.diff(x, 2).subs(x, 0) - 2*c2_A - c1_A**2)/2
assert sp.cancel(c2_DA.subs({pe: pe_of_s, qe: qe_of_s})
                 + dv_of_s*(4*dv_of_s-3)/(2*(2*dv_of_s-1)**2)) == 0
# Exact 3rd radial constraint E_wr|_{wr=wb} = 0 (derived in verify_radial_boost_and_tdiff.py by varying e^r = e^{wr} dr):
E_wr_iso = (r / 2) * (
    dv * r * up**2 + 4 * dv * r * up * wbp + 4 * dv * r * wbp**2
    + 4 * dv * up + 8 * dv * wbp - 4 * r * up * wbp - 2 * r * wbp**2 - 4 * up - 4 * wbp
)
E_wr_phys = sp.cancel(E_wr_iso.subs({up: up_hs, wbp: wbp_hs}).subs({dv: dv_of_s, pe: pe_of_s, qe: qe_of_s}))
assert E_wr_phys == 0
# Exact Nordtvedt identity 4*beta - gamma - 3 == 0 (Ualikhanova & Hohmann 2019)
# AND Type 8 (dv = 2/3) NO static Newtonian limit check (h00, str diverge as 1/(3*dv - 2)):
assert sp.cancel(4 * beta_s - gamma_s - 3) == 0
type8_eq = [eq.subs(dv, sp.Rational(2, 3)) for eq in newton_eq]
assert sp.expand(type8_eq[0]-type8_eq[1]) == rho_s
assert sp.linsolve(type8_eq, (s00, str_)) == sp.EmptySet
print("  [PASS] Exact 3rd radial constraint E_wr == 0, Nordtvedt 4*beta-gamma=3 (Ualikhanova-Hohmann 2019),")
print("         and Type 8 (dv = 2/3) inconsistency (no static Newtonian limit)!")
print("  [PASS] Exact shell defect: D - alpha = [dv/(2*dv - 1)]*(m/r) + O(m^2/r^2); D == alpha identically at dv = 0!")


# ------------------------------------------------------------------------------
# THEOREM 5: QUADRATIC NON-METRICITY — FULL DIFFEO vs 2-PARAM LINEAR TDiff PLANE
# ------------------------------------------------------------------------------
banner("THEOREM 5. QUADRATIC NON-METRICITY AND A STATIC DUST SOURCE")
# Here s_mat is the full metric perturbation h=delta g, unlike the symmetric
# coframe s=h/2 in the preceding sections. L_nonmet returns sum(q_i J_i).
q1, q2, q3, q4, q5 = sp.symbols("q1 q2 q3 q4 q5", real=True)
def L_nonmet(s_mat):
    Q = [[[q[a] * s_mat[m, n] for n in range(4)] for m in range(4)] for a in range(4)]
    Q1_v = [sum(eta[m, m] * Q[a][m][m] for m in range(4)) for a in range(4)]
    Q2_v = [sum(eta[a, a] * Q[a][a][n] for a in range(4)) for n in range(4)]
    J1 = sum(eta[a, a] * eta[m, m] * eta[n, n] * Q[a][m][n]**2 for a in range(4) for m in range(4) for n in range(4))
    J2 = sum(eta[a, a] * eta[m, m] * eta[n, n] * Q[a][m][n] * Q[m][a][n] for a in range(4) for m in range(4) for n in range(4))
    J3 = sum(eta[a, a] * Q1_v[a]**2 for a in range(4))
    J4 = sum(eta[a, a] * Q2_v[a]**2 for a in range(4))
    J5 = sum(eta[a, a] * Q1_v[a] * Q2_v[a] for a in range(4))
    return sp.expand(q1 * J1 + q2 * J2 + q3 * J3 + q4 * J4 + q5 * J5)

Sv = sp.zeros(4, 4); Sv[0, 1] = Sv[1, 0] = s_vars[(0, 1)]; Sv[1, 3] = Sv[3, 1] = s_vars[(1, 3)]
L_nm_v = sp.expand(L_nonmet(Sv))
Ss = sp.zeros(4, 4)
Ss[0, 0] = s_vars[(0, 0)]; Ss[0, 3] = Ss[3, 0] = s_vars[(0, 3)]; Ss[3, 3] = s_vars[(3, 3)]
Ss[1, 1] = str_; Ss[2, 2] = str_
L_nm_s = sp.expand(L_nonmet(Ss))

# In the coincident gauge q2 and q4 enter only as their sum at this order.
c_w2_s01 = sp.simplify(L_nm_v.coeff(s_vars[(0, 1)], 2).coeff(w, 2))
c_w2_s00 = sp.simplify(L_nm_s.coeff(s_vars[(0, 0)], 2).coeff(w, 2))
c_k2_s00 = sp.simplify(L_nm_s.coeff(s_vars[(0, 0)], 2).coeff(k, 2))
sol_stegr = sp.solve([q1 + sp.Rational(1, 4), c_w2_s01, c_w2_s00, c_k2_s00], [q1, q2, q3, q5])
assert sol_stegr[q1] == -sp.Rational(1, 4) and sol_stegr[q3] == sp.Rational(1, 4) and sol_stegr[q5] == -sp.Rational(1, 2)
assert sp.simplify(sol_stegr[q2] + q4 - sp.Rational(1, 2)) == 0
# Verify both independent scalar gauge generators and a transverse generator.
L_diff = L_nm_s.subs(sol_stegr)
assert sp.expand(-2*w*L_diff.diff(s00) + k*L_diff.diff(s_vars[0, 3])) == 0
assert sp.expand(-w*L_diff.diff(s_vars[0, 3]) + 2*k*L_diff.diff(s_vars[3, 3])) == 0
L_trans = L_nm_v.subs({q1: -sp.Rational(1, 4), q2: sp.Rational(1, 2) - q4})
assert sp.expand(-w*L_trans.diff(s01) + k*L_trans.diff(s_vars[1, 3])) == 0
print("  [PASS] Full linear diffeomorphisms give the STEGR quadratic form.")

# Part 5B: Full 2-parameter linear TDiff plane (arbitrary q3, q5 at q1=-1/4, q2+q4=1/2; Alvarez et al. 2006):
h_tr, xi_t = sp.symbols("h_tr xi_t", real=True)
L_td_2p = sp.expand(L_nm_s.subs({q1: -sp.Rational(1, 4), q2: sp.Rational(1, 2) - q4}))
L_td_shift = sp.expand(L_td_2p.subs({
    s_vars[(0, 0)]: s_vars[(0, 0)] - w * k * xi_t,
    s_vars[(0, 3)]: s_vars[(0, 3)] + sp.Rational(1, 2) * (w**2 + k**2) * xi_t,
    s_vars[(3, 3)]: s_vars[(3, 3)] - w * k * xi_t,
}) - L_td_2p)
assert L_td_shift == 0
L_td_h = sp.expand(L_td_2p.subs({s_vars[(0, 3)]: 0, s_vars[(0, 0)]: s_vars[(3, 3)] + 2 * str_ - h_tr}))
sol_td = sp.solve([sp.diff(L_td_h, s_vars[(3, 3)]), sp.diff(L_td_h, str_)], [s_vars[(3, 3)], str_])
L_td_red = sp.factor(sp.expand(L_td_h.subs(sol_td)))
C_td = sp.factor(sp.cancel(L_td_red / ((w**2 - k**2) * h_tr**2)))
C = 12*q5**2 + 4*q5 + 1 - 8*q3
U = 2*q5 + 1
boundary = {q3: (12*q5**2 + 4*q5 + 1)/8}
weyl = {q5: -sp.Rational(1, 4), q3: sp.Rational(3, 32)}
stegr = {q5: -sp.Rational(1, 2), q3: sp.Rational(1, 4)}
assert sp.expand(C_td-C/8) == 0
assert C_td.subs(weyl) == C_td.subs(stegr) == 0
# The entire vacuum boundary is the Fierz-Pauli form after a trace shift.
# The transformation is singular precisely at the Weyl point.
h00, h33, transverse = s00, s_vars[3, 3], str_
h_trace = -h00+h33+2*transverse
shift = (q5+sp.Rational(1, 2))*h_trace
L_fp_shifted = L_td_2p.subs(stegr).xreplace(
    {h00: h00+shift, h33: h33-shift, transverse: transverse-shift})
assert sp.expand(L_td_2p.subs(boundary)-L_fp_shifted) == 0
# Include the H2 source before solving. In h units the action divided by
# M_Pl^2 is (L_nonmet + rho_s*h00)/2. Set the static scalar shift to zero.
fields_nm = (h00, h33, transverse)
L_dust = (L_td_2p.subs({w: 0, s_vars[0, 3]: 0}) + rho_s*h00)/2
E_dust = sp.Matrix([L_dust.diff(field) for field in fields_nm])
null = sp.Matrix([-U, -(6*q5+1), U])
assert sp.expand(null.dot(E_dust.subs(boundary)) + U*rho_s/2) == 0
assert sp.linsolve(E_dust.subs(weyl), fields_nm) == sp.EmptySet
assert sp.linsolve(E_dust.subs(stegr), fields_nm) == sp.FiniteSet(
    (rho_s/k**2, h33, rho_s/k**2))
sol_dust = sp.solve(E_dust, fields_nm)
assert sp.cancel(sol_dust[transverse]/sol_dust[h00] - (C-U**2)/(C+U**2)) == 0
print("  [PASS] C>0 gives a positive propagating scalar. C=0 has no such mode.")
print("  [PASS] Static dust consistency requires (2*q5+1)*rho_s=0 on C=0.")
print("         The Weyl point fails the H2 source test. STEGR admits a response.")


# ------------------------------------------------------------------------------
# THEOREM 6: SCALAR-COFRAME G(phi)*B — ZERO-HAIR EQUIVALENCE & PROPER CARTESIAN 4D BOOST
# ------------------------------------------------------------------------------
banner("THEOREM 6: SCALAR-COFRAME G(phi)*B EQUIVALENCE & PROPER CARTESIAN 4D BOOST")
A_f = sp.Function("A")(t_s, r_s)
B_f = sp.Function("B")(t_s, r_s)
lam = sp.Function("lam")(t_s, r_s)
G_f = sp.Function("G")(t_s, r_s)
eps, th_s, ph_ang = sp.symbols("eps th ph_ang", positive=True)

# Proper (good) Cartesian isotropic tetrad rotated into spherical coordinates (T^a_{mn} == 0 in flat space!):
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
L_B1 = G_f * eB_1
EL_lam = sp.factor(sp.cancel(
    sp.diff(L_B1, lam)
    - sp.diff(sp.diff(L_B1, sp.diff(lam, t_s)), t_s)
    - sp.diff(sp.diff(L_B1, sp.diff(lam, r_s)), r_s)
    + sp.diff(sp.diff(L_B1, sp.diff(lam, t_s, 2)), t_s, 2)
    + sp.diff(sp.diff(L_B1, sp.diff(lam, t_s, r_s)), t_s, r_s)
    + sp.diff(sp.diff(L_B1, sp.diff(lam, r_s, 2)), r_s, 2)
))
expected_EL = 2*r_s**2*(sp.diff(B_f**2, t_s)*sp.diff(G_f, r_s)
                       - sp.diff(B_f**2, r_s)*sp.diff(G_f, t_s))
assert sp.simplify(EL_lam - expected_EL) == 0
# Probe each derivative term separately. Substituting a static ansatz into
# both sides of the symbolic identity would otherwise pass it vacuously.
for scale, coupling, target in ((1+t_s, r_s, 4*r_s**2*(1+t_s)),
                                (1+r_s, t_s, -4*r_s**2*(1+r_s))):
    probe = EL_lam.subs({B_f: scale, G_f: coupling}).doit()
    assert sp.expand(probe-target) == 0
assert sp.simplify(EL_lam.subs(G_f, B_f**2).doit()) == 0
assert sp.simplify(EL_lam.subs({B_f: sp.Function("a")(t_s),
                               G_f: sp.Function("G0")(t_s)}).doit()) == 0
print("  [PASS] Time-dependent radial boost constraint, including homogeneous FLRW.")

# Standalone static scalar sector, with no additional phase source.
xi_s = sp.Symbol("xi", real=True)
Mpl, mq = sp.symbols("M_Pl m_q", positive=True)
phi = sp.Function("phi")(r)
V = sp.Function("V")(phi)
php = phi.diff(r)
weight = r**2*sp.exp(u_f + wb_f)
Q_gr = 2*up*wbp + wbp**2
Q_scalar = Mpl**2*Q_gr - xi_s*Mpl*php*(up + 2*wbp) - php**2/2
L_scalar = weight*(Q_scalar - sp.exp(2*wb_f)*V)
charge = weight*(php + xi_s*Mpl*(up + 2*wbp))
eq_scalar = L_scalar.diff(phi) - L_scalar.diff(php).diff(r)
assert sp.simplify(eq_scalar - charge.diff(r) + weight*sp.exp(2*wb_f)*V.diff(phi)) == 0
assert sp.simplify((charge.diff(r) - eq_scalar).subs(V, mq**2*phi**2/2).doit()
                   - weight*sp.exp(2*wb_f)*mq**2*phi) == 0
zero_charge = {php: -xi_s*Mpl*(up+2*wbp)}
assert sp.expand(Q_scalar.subs(zero_charge) - Mpl**2*Q_iso.subs(dv, -xi_s**2)) == 0
print("  [PASS] Static map dv=-xi^2 for V=0 and zero scalar charge.")
print("         A nonconstant potential contributes a source to the radial equation.")


# ------------------------------------------------------------------------------
# THEOREM 7: OPERATIONAL READOUT & FULL COUPLED RefG v6 SCHWARZSCHILD EQUILIBRIUM
# ------------------------------------------------------------------------------
banner("THEOREM 7: MILLIMETER/CLOCK READOUT & COUPLED RefG v6 VACUUM")
A_iso = (1 - m / (2 * r)) / (1 + m / (2 * r))
B_iso = (1 + m / (2 * r))**2
R_iso = r * B_iso
D_iso = sp.cancel(sp.diff(R_iso, r) / B_iso)
assert sp.cancel(A_iso**2 - (1 - 2 * m / R_iso)) == 0
assert sp.cancel(D_iso - A_iso) == 0
print("  [PASS] Vacuum Schwarzschild (derived in Thm 4 at dv=0): A^2 == 1 - 2m/R AND D == A to all orders!")

# Evaluate the v6 phase directly in regular ingoing PG coordinates, including
# the future horizon. The shift is positive in ds^2=-dT^2+(dR+v dT)^2+R^2 dOmega^2.
R_sch, X00, P2 = sp.symbols("R_sch X00 P2", positive=True)
v_pg = sp.sqrt(2*m/R_sch)
g_pg = sp.diag(v_pg**2-1, 1, R_sch**2, R_sch**2*sp.sin(th_s)**2)
g_pg[0, 1] = g_pg[1, 0] = v_pg
gi_pg = g_pg.inv().applyfunc(sp.simplify)
assert gi_pg[:2, :2].subs(R_sch, 2*m) == sp.Matrix([[-1, 1], [1, 0]])
coord_pg = (t_s, R_sch, th_s, ph_ang)
Gamma = [[[sp.simplify(sum(gi_pg[a, d] * (
    g_pg[d, b].diff(coord_pg[c]) + g_pg[d, c].diff(coord_pg[b])
    - g_pg[b, c].diff(coord_pg[d])) for d in indices)/2)
    for c in indices] for b in indices] for a in indices]
for i in indices:
    for j in indices:
        Ric = sum(Gamma[a][i][j].diff(coord_pg[a]) - Gamma[a][i][a].diff(coord_pg[j])
                  + sum(Gamma[a][i][j]*Gamma[b][a][b] - Gamma[a][i][b]*Gamma[b][j][a]
                        for b in indices) for a in indices)
        assert sp.simplify(sp.trigsimp(Ric)) == 0
phase_grad = sp.Matrix([sp.sqrt(2*X00), 0, 0, 0])
X_pg = -(phase_grad.T*gi_pg*phase_grad)[0]/2
assert X_pg == X00
chi, modulus, alpha = sp.symbols("X phi alpha", real=True)
X0 = X00*sp.exp(2*alpha*modulus/Mpl)
P = P2*(chi-X0)**2/2 - mq**2*modulus**2/2
vacuum = {modulus: 0, chi: X_pg}
P_X = P.diff(chi).subs(vacuum)
assert P_X*gi_pg*phase_grad == sp.zeros(4, 1)
assert P_X*phase_grad*phase_grad.T + P.subs(vacuum)*g_pg == sp.zeros(4)
assert P.diff(modulus).subs(vacuum) == 0
A_theta = P.diff(chi) + 2*chi*P.diff(chi, 2)
assert A_theta.subs(vacuum) == 2*P2*X00
exc = sp.Symbol("exc", positive=True)
cs_sq = (P.diff(chi)/A_theta).subs(chi, X0*(1+exc))
assert sp.simplify(cs_sq - exc/(2+3*exc)) == 0
# v6/theory.tex, individual cubic operator at fixed M. Only the one-sided
# scaling is tested. At zero sound speed the rescaling is singular.
lambda3_over_M = sp.sqrt(exc**sp.Rational(7, 4)/(
    sp.sqrt(1+exc)*(2+3*exc)**sp.Rational(1, 4)))
assert sp.limit(lambda3_over_M/exc**sp.Rational(7, 8), exc, 0, dir="+") == 2**(-sp.Rational(1, 8))
# Also verify finite PG horizon torsion scalars (resolving static-frame horizon divergence in Lopez et al. 2025):
T_c, x_c, y_c, z_c = sp.symbols("T_c x_c y_c z_c", real=True)
rr_c = sp.sqrt(x_c**2 + y_c**2 + z_c**2)
v_pg_c = sp.sqrt(2 * m / rr_c)
e_pg_c = sp.Matrix([[1, 0, 0, 0], [v_pg_c * x_c / rr_c, 1, 0, 0], [v_pg_c * y_c / rr_c, 0, 1, 0], [v_pg_c * z_c / rr_c, 0, 0, 1]])
pt_c = {x_c: R_sch, y_c: 0, z_c: 0}
e_pg_inv_c = sp.simplify(e_pg_c.subs(pt_c).inv())
cc = [T_c, x_c, y_c, z_c]
T_pg_on = [[[sp.simplify(eta[a, a] * sum(
    e_pg_inv_c[m_i, b] * e_pg_inv_c[n_i, c] * (sp.diff(e_pg_c[a, n_i], cc[m_i]) - sp.diff(e_pg_c[a, m_i], cc[n_i])).subs(pt_c)
    for m_i in range(4) for n_i in range(4))) for c in range(4)] for b in range(4)] for a in range(4)]
v_pg_on = [sp.simplify(sum(eta[a, a] * T_pg_on[a][a][c] for a in range(4))) for c in range(4)]
I1_pg = sp.simplify(sum(eta[a, a] * eta[b, b] * eta[c, c] * T_pg_on[a][b][c]**2 for a in range(4) for b in range(4) for c in range(4)))
I2_pg = sp.simplify(sum(eta[a, a] * eta[b, b] * eta[c, c] * T_pg_on[a][b][c] * T_pg_on[b][a][c] for a in range(4) for b in range(4) for c in range(4)))
I3_pg = sp.simplify(sum(eta[c, c] * v_pg_on[c]**2 for c in range(4)))
t2_pg = sp.simplify(sp.Rational(1, 2) * (I1_pg + I2_pg - I3_pg))
a2_pg = sp.simplify(-(I1_pg - 2*I2_pg)/18)
assert sp.simplify(t2_pg + 9*m/(2*R_sch**3)) == 0 and I3_pg == t2_pg
assert a2_pg == 0 and sp.simplify(I1_pg/4 + I2_pg/2 - I3_pg) == 0
print("  [PASS] PG Ricci tensor, phase current, modulus source and stress vanish.")
print("  [PASS] Horizon-regular PG torsion has t^2=v^2=-9m/(2R^3) and a^2=T_TEGR=0.")
print("  [OPEN] Stability at zero excitation and cosmological matching.")
print("         The individual cubic scale vanishes as epsilon^(7/8) at fixed M.")

print("\n" + "=" * 78)
print("Module 12 checks passed on the domains in audit.md. Full G-0 remains open.")
print("=" * 78)
