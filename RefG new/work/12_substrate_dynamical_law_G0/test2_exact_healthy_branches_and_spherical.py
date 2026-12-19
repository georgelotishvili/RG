"""G-0, test 2. Minkowski vectors, scalars and static isotropic solutions.

Solve constraints for k != 0, treating the vector degeneracy at da = 9/2
and the static source obstruction at dv = 2/3 separately. Check the two
isotropic Euler-Lagrange equations and the independent radial constraint
on the Schwarzschild-connected branch. PPN coefficients assume a standard
weak-field expansion. No observational likelihood is fitted.
"""
import sympy as sp

if not __debug__:
    raise RuntimeError("Run this script without -O to enable the checks.")

print("=" * 80)
print("PART 1: EXACT REDUCED VECTOR & SCALAR KINETIC MATRICES (WITH ct = 2/3)")
print("=" * 80)

w = sp.Symbol("w", real=True)
k = sp.Symbol("k", positive=True)
dt, dv, da = sp.symbols("dt dv da", real=True)
ct = sp.Rational(2, 3) + dt
cv = -sp.Rational(2, 3) + dv
ca = sp.Rational(3, 2) + da  # Canonical a_m = (1/6) eps T: a^2 = -(1/18)(I1 - 2 I2) => ca_TEGR = 3/2

eta = sp.diag(-1, 1, 1, 1)
p = [-w, sp.Integer(0), sp.Integer(0), k]

# --- Vector sector (h01, h31, h10) ---
h01, h31, h10 = sp.symbols("h01 h31 h10")
h = sp.zeros(4, 4)
h[0, 1] = h01; h[3, 1] = h31; h[1, 0] = h10

c1 = sp.Rational(1, 2) * ct - sp.Rational(1, 18) * ca
c2 = sp.Rational(1, 2) * ct + sp.Rational(1, 9) * ca
c3 = -sp.Rational(1, 2) * ct + cv

def build_L(hmat):
    T = [[[p[m] * hmat[l, n] - p[n] * hmat[l, m] for n in range(4)] for m in range(4)] for l in range(4)]
    I1 = sum(eta[l,l]*eta[m,m]*eta[n,n]*T[l][m][n]**2 for l in range(4) for m in range(4) for n in range(4))
    I2 = sum(eta[l,l]*eta[m,m]*eta[n,n]*T[l][m][n]*T[m][l][n] for l in range(4) for m in range(4) for n in range(4))
    v = [sum(eta[r,r]*T[r][r][m] for r in range(4)) for m in range(4)]
    I3 = sum(eta[m,m]*v[m]**2 for m in range(4))
    return sp.expand(-sp.Rational(1, 2) * (c1*I1 + c2*I2 + c3*I3))

L_vec = build_L(h).subs(dt, 0)
# Generic constraint for k != 0, da != 9/2.
assert sp.factor(sp.diff(L_vec, h10, 2) - k**2 * (9 - 2*da) / 18) == 0
sol_h10 = sp.solve(sp.diff(L_vec, h10), h10)[0]
L_vec_red = sp.simplify(L_vec.subs(h10, sol_h10))

M_vr = sp.Matrix([[sp.simplify(sp.diff(L_vec_red, u, v)) for v in (h01, h31)] for u in (h01, h31)])
print("Reduced 2x2 Vector matrix (h01, h31) after eliminating h10 (with ct=2/3):")
sp.pprint(M_vr.applyfunc(sp.factor))
det_red = sp.factor(M_vr.det())
assert sp.cancel(det_red + 4*da*dv*(w**2-k**2)**2/(2*da-9)) == 0
print("\ndet(M_vr) =", det_red)

# Check Branch A: da = 0, dv != 0 (pure bulk detuning!)
M_vr_da0 = sp.simplify(M_vr.subs(da, 0))
print("\n[Branch da = 0, dv != 0] Reduced 2x2 Vector matrix:")
sp.pprint(M_vr_da0.applyfunc(sp.factor))
print("Eigenvalues at da = 0:", [sp.factor(e) for e in M_vr_da0.eigenvals()])
e0 = sp.simplify(L_vec_red.subs(da, 0))
print("L_vec_red(da=0) =", sp.factor(e0))

# Check Branch B: dv = 0, da != 0 (pure twist detuning — Kalb-Ramond!)
e1 = sp.simplify(L_vec_red.subs(dv, 0))
assert sp.expand(e0 + dv * (w*h01 + k*h31)**2 / 2) == 0
assert sp.cancel(e1 - 2*da * (k*h01 + w*h31)**2 / (2*da-9)) == 0
print("\n[Branch dv = 0, da != 0 and da != 9/2] L_vec_red =", sp.factor(e1))

# Check special case 2*da - 9 = 0 (i.e. da = 9/2, ca = 6, where c1 = 1/3 - 1/3 = 0!):
print("\nDenominator of sol_h10:", sp.factor(sp.denom(sp.together(sol_h10))))
L_vec_special = sp.simplify(L_vec.subs(da, sp.Rational(9, 2)))
print("[Special case da = 9/2, ca = 6 (c1 = 0)] L_vec =", sp.factor(L_vec_special))
M_vsp = sp.Matrix([[sp.simplify(sp.diff(L_vec_special, u, v)) for v in (h01, h31, h10)] for u in (h01, h31, h10)])
constraint = sp.diff(L_vec_special, h10)
assert sp.expand(constraint - k * (k*h01 + w*h31)) == 0
assert sp.expand(M_vsp.det() - dv*k**2*(w**2-k**2)**2) == 0
print("Multiplier equation at da = 9/2:", sp.factor(constraint), "= 0")
# See test5 for the corresponding constrained Hamiltonian.

# Scalar gauge h03 = h33 = 0. Here s00 = h00, s03 = h30/2, b03 = -h30/2.
# Matter couples via s_mn T^mn with rho_s = T00 / M_Pl^2.
# At w = 0, h00 = -Phi and str = -Psi.
h00, h30, str_, rho_s = sp.symbols("h00 h30 str rho_s")
hs = sp.zeros(4, 4)
hs[0, 0] = h00; hs[3, 0] = h30; hs[1, 1] = str_; hs[2, 2] = str_
L_sc = build_L(hs).subs(dt, 0)
sol_h00 = sp.solve(sp.diff(L_sc, h00), h00)[0]
sol_h30 = sp.solve(sp.diff(L_sc, h30), h30)[0]
L_sc_red = sp.simplify(L_sc.subs({h00: sol_h00, h30: sol_h30}))
assert sp.cancel(L_sc_red - (3*dv - 2) * (w**2 - k**2) * str_**2 / dv) == 0
print("\nReduced scalar Lagrangian (ct = 2/3, dv != 0, vacuum):", sp.factor(L_sc_red))
print("Positive scalar kinetic coefficient for dv < 0 or dv > 2/3.")
print("  Kinetic coeff of (1/2)*(w^2 - k^2)*str^2:", sp.factor(sp.diff(L_sc_red, str_, 2) / (w**2 - k**2)))

# Static Newtonian coupling (w = 0): L_static = L_sc(w=0) + h00 * rho_s
L_stat = L_sc.subs(w, 0) + h00 * rho_s
sol_stat = sp.solve([sp.diff(L_stat, h00), sp.diff(L_stat, str_)], [h00, str_])
print("\nStatic weak-field solution (w=0, s00=-Phi, str=-Psi) with ct=2/3:")
print("  h00 (-Phi) =", sp.factor(sol_stat[h00]))
print("  str (-Psi) =", sp.factor(sol_stat[str_]))
gamma_lin = sp.simplify(sol_stat[str_] / sol_stat[h00])
G_eff_ratio = sp.simplify(sol_stat[h00] / sol_stat[h00].subs(dv, 0))
assert sp.cancel(gamma_lin - (dv-1)/(2*dv-1)) == 0
assert sp.cancel(G_eff_ratio - 2*(2*dv-1)/(3*dv-2)) == 0
print("  Linear gamma_PPN for dv != 1/2, 2/3 =", sp.factor(gamma_lin))
print("  G_N(dv) / G_N(TEGR) for dv != 2/3   =", sp.factor(G_eff_ratio))
# At dv = 2/3 the source equations must be solved before dividing by 3*dv-2.
eq8 = [sp.diff(L_stat, field).subs(dv, sp.Rational(2, 3)) for field in (h00, str_)]
assert sp.expand(eq8[0] - eq8[1] - rho_s) == 0
assert sp.linsolve(eq8, [h00, str_]) == sp.EmptySet
assert sol_stat[h00].subs(dv, sp.Rational(1, 2)) == 0
print("  Type 8 requires rho_s = 0. The Newtonian response to static dust fails.")

# Retain ct as an arbitrary modulus before the overall normalization.
L_sc_gen = build_L(hs).subs(w, 0) + h00 * rho_s
sol_sg = sp.solve([sp.diff(L_sc_gen, h00), sp.diff(L_sc_gen, str_)], [h00, str_])
print("  General (ct, cv, ca) gamma_PPN =", sp.factor(sol_sg[str_] / sol_sg[h00]))

print("\n" + "=" * 80)
print("PART 2: EXACT NONLINEAR STATIC SPHERICAL EOM & HAYASHI-SHIRAFUJI SOLUTION")
print("=" * 80)
# Static Cartesian isotropic coframe, e^0 = A(r) dt, e^i = B(r) dx^i.
# Spherical symmetry lets us evaluate scalars at (r, 0, 0).
r = sp.symbols("r", positive=True)
A = sp.Function("A")(r)
B = sp.Function("B")(r)
Ap = sp.diff(A, r)
Bp = sp.diff(B, r)

# At (x, y, z) = (r, 0, 0): d_x = d/dr, d_y = 0, d_z = 0, d_t = 0!
# e^0_0 = A, e^1_1 = B, e^2_2 = B, e^3_3 = B.
# Nonzero derivatives of e^a_nu:
#   d_1 e^0_0 = A'   => T^0_{10} = A', T^0_{01} = -A'
#   d_1 e^2_2 = B'   => T^2_{12} = B', T^2_{21} = -B'
#   d_1 e^3_3 = B'   => T^3_{13} = B', T^3_{31} = -B'
# (d_1 e^1_1 = B' gives T^1_{11} = 0!)
# Convert to spacetime indices T^l_{mn} = e_a^l T^a_{mn}:
#   T^0_{10} = A'/A, T^0_{01} = -A'/A
#   T^2_{12} = B'/B, T^2_{21} = -B'/B
#   T^3_{13} = B'/B, T^3_{31} = -B'/B
# Metric: g = diag(-A^2, B^2, B^2, B^2), g_inv = diag(-1/A^2, 1/B^2, 1/B^2, 1/B^2), e = A B^3!
g = sp.diag(-A**2, B**2, B**2, B**2)
ginv = sp.diag(-1/A**2, 1/B**2, 1/B**2, 1/B**2)
T_up = [[[sp.Integer(0) for _ in range(4)] for _ in range(4)] for _ in range(4)]
T_up[0][1][0] = Ap/A; T_up[0][0][1] = -Ap/A
T_up[2][1][2] = Bp/B; T_up[2][2][1] = -Bp/B
T_up[3][1][3] = Bp/B; T_up[3][3][1] = -Bp/B

# Lower first index: T_{l m n} = g_{l k} T^k_{m n}
T_dn_s = [[[g[l, l] * T_up[l][m][n] for n in range(4)] for m in range(4)] for l in range(4)]

# Compute invariants I1, I2, I3, a2!
I1_s = sp.simplify(sum(ginv[l,l]*ginv[m,m]*ginv[n,n]*T_dn_s[l][m][n]**2
                       for l in range(4) for m in range(4) for n in range(4)))
I2_s = sp.simplify(sum(ginv[l,l]*ginv[m,m]*ginv[n,n]*T_dn_s[l][m][n]*T_dn_s[m][l][n]
                       for l in range(4) for m in range(4) for n in range(4)))
v_s = [sp.simplify(sum(T_up[k][k][m] for k in range(4))) for m in range(4)]
I3_s = sp.simplify(sum(ginv[m,m]*v_s[m]**2 for m in range(4)))
a2_s = sp.simplify(-sp.Rational(1, 18) * (I1_s - 2 * I2_s))
t2_s = sp.simplify(sp.Rational(1, 2)*(I1_s + I2_s - I3_s))
assert a2_s == 0

print("Static spherical isotropic invariants:")
print("  I1 =", I1_s)
print("  I2 =", I2_s)
print("  I3 (v^2) =", I3_s)
print("  t^2 =", t2_s)
print("  a^2 =", a2_s, "  (axial twist IDENTICALLY ZERO for diagonal static spherical!)")

# Check TEGR: T_TEGR = (2/3) t^2 - (2/3) v^2
T_TEGR_s = sp.simplify(sp.Rational(2, 3)*t2_s - sp.Rational(2, 3)*I3_s)
print("  T_TEGR =", sp.factor(T_TEGR_s))
# The common angular integral and M_Pl^2 are factored out.
m_par = sp.symbols("m", positive=True)
L_eff_tegr = sp.simplify(-r**2 * A * B**3 * T_TEGR_s / 2)
def EL(L, f):
    return sp.simplify(sp.diff(L, f) - sp.diff(sp.diff(L, sp.diff(f, r)), r))

E_A_tegr = EL(L_eff_tegr, A)
E_B_tegr = EL(L_eff_tegr, B)
schw_sub = {A: (1 - m_par/(2*r))/(1 + m_par/(2*r)), B: (1 + m_par/(2*r))**2}
schw_residuals = [sp.simplify(eq.subs(schw_sub).doit()) for eq in (E_A_tegr, E_B_tegr)]
assert schw_residuals == [0, 0]
print("TEGR Schwarzschild residuals (E_A, E_B):", schw_residuals)

# NOW TEST GENERAL BULK-TO-SHEAR DETUNING dv = cv + 2/3 (with ct = 2/3)!
# Use logarithmic variables u = ln A, wb = ln B so A*B^3 = exp(u + 3*wb), A'/A = u', B'/B = wb'!
# Then L_eff = r^2 * exp(u + 3*wb) * [B^(-2)] * F(u', wb') = r^2 * exp(u + wb) * F(u', wb')!
u_f = sp.Function("u")(r)
wb_f = sp.Function("wb")(r)
up_f = sp.diff(u_f, r)
wbp_f = sp.diff(wb_f, r)
# From I1, I2, I3: A'/A = u', B'/B = wb'
# Let's substitute A = exp(u), B = exp(wb) into t2_s and I3_s directly!
sub_log = {A: sp.exp(u_f), B: sp.exp(wb_f)}
t2_log = sp.simplify(t2_s.subs(sub_log).doit() * sp.exp(2*wb_f))   # B^2 * t^2
I3_log = sp.simplify(I3_s.subs(sub_log).doit() * sp.exp(2*wb_f))   # B^2 * v^2
print("\nLog-variable invariants (multiplied by B^2):")
print("  B^2 * t^2 =", sp.factor(t2_log))
print("  B^2 * v^2 =", sp.factor(I3_log))

assert sp.expand(t2_log - (up_f - wbp_f)**2) == 0
assert sp.expand(I3_log - (up_f + 2*wbp_f)**2) == 0
Q_quad = sp.expand(-(sp.Rational(2, 3)*t2_log + (-sp.Rational(2, 3) + dv)*I3_log) / 2)
print("  Quadratic form Q(u', wb') =", Q_quad)
# Notice Euler-Lagrange divided by exp(u + wb):
#   dL/du - d/dr(dL/du') = exp(u+wb) * [ r^2 Q - d/dr(r^2 dQ/du') - (u'+wb') r^2 dQ/du' ] = 0!
#   dL/dwb - d/dr(dL/dwb') = exp(u+wb) * [ r^2 Q - d/dr(r^2 dQ/dwb') - (u'+wb') r^2 dQ/dwb' ] = 0!
# PURELY RATIONAL IN (u', wb', u'', wb'') — ZERO EXPONENTIALS OR FRACTIONAL POWERS!!
E_u = sp.simplify(r**2 * Q_quad - sp.diff(r**2 * sp.diff(Q_quad, up_f), r) - (up_f + wbp_f) * r**2 * sp.diff(Q_quad, up_f))
E_wb = sp.simplify(r**2 * Q_quad - sp.diff(r**2 * sp.diff(Q_quad, wbp_f), r) - (up_f + wbp_f) * r**2 * sp.diff(Q_quad, wbp_f))
print("  Notice E_u - E_wb (first integral!!):", sp.factor(E_u - E_wb))

# Test Hayashi-Shirafuji exact ansatz in log variables!
#   A(r) = (1 - m/(p*r))^(p/2) * (1 + m/(q*r))^(-q/2)
#   B(r) = (1 - m/(p*r))^(1-p/2) * (1 + m/(q*r))^(1+q/2)
# => u'(r) = (m/2) * [ 1/(r*(r - m/p)) + 1/(r*(r + m/q)) ]
# => wb'(r) = (m/r) * [ (1/p - 1/2)/(r - m/p) - (1/q + 1/2)/(r + m/q) ]
p_e, q_e = sp.symbols("p_e q_e", real=True, nonzero=True)
up_hs = (m_par / 2) * (1 / (r * (r - m_par / p_e)) + 1 / (r * (r + m_par / q_e)))
wbp_hs = (m_par / r) * ((1 / p_e - sp.Rational(1, 2)) / (r - m_par / p_e)
                        - (1 / q_e + sp.Rational(1, 2)) / (r + m_par / q_e))
sub_hs = {
    sp.diff(u_f, r, 2): sp.diff(up_hs, r),
    sp.diff(wb_f, r, 2): sp.diff(wbp_hs, r),
    up_f: up_hs,
    wbp_f: wbp_hs
}
# Check E_u and E_wb as exact rational functions of r!
eu_hs = sp.together(E_u.subs(sub_hs))
ewb_hs = sp.together(E_wb.subs(sub_hs))
num_u = sp.Poly(sp.numer(eu_hs), r)
num_wb = sp.Poly(sp.numer(ewb_hs), r)
print("\nNumerator polynomial coeffs of E_u in r (all must vanish for EXACT nonlinear solution!):")
for deg, c in zip(range(num_u.degree(), -1, -1), num_u.all_coeffs()):
    print(f"  r^{deg}: {sp.factor(c)}")
print("Numerator polynomial coeffs of E_wb in r:")
for deg, c in zip(range(num_wb.degree(), -1, -1), num_wb.all_coeffs()):
    print(f"  r^{deg}: {sp.factor(c)}")

# Solve ALL polynomial coefficients simultaneously for (p_e, q_e) in terms of dv!
all_eqs = [sp.factor(c) for c in num_u.all_coeffs() + num_wb.all_coeffs() if c != 0]
sol_pq = sp.solve(all_eqs, [p_e, q_e], dict=True)
print("\nIsotropic candidate roots (before radial constraint):", sol_pq)
# Use the third equation varied before imposing w_r = w_b, as in verify_radial_boost_and_tdiff.
E_wr = r * ((dv - 1)*up_hs + (2*dv - 1)*wbp_hs) * 2 + r**2 * (
    dv*(up_hs + 2*wbp_hs)**2/2 - 2*up_hs*wbp_hs - wbp_hs**2
)
root = sp.sqrt(4 - 6*dv)
phys = {p_e: (4*dv + 2*root)/(dv+2), q_e: (-4*dv + 2*root)/(dv+2)}
# (p,q) and (-q,-p) encode the same exterior A and B.
swapped = {p_e: -phys[q_e], q_e: -phys[p_e]}
spur = {p_e: 4*dv/(dv+2), q_e: -4*dv/(dv+2)}
for candidate in (phys, swapped, spur):
    assert any(all(sp.simplify(s[v] - candidate[v]) == 0 for v in (p_e, q_e)) for s in sol_pq)
    assert sp.simplify(eu_hs.subs(candidate)) == 0
    assert sp.simplify(ewb_hs.subs(candidate)) == 0
    if candidate != spur:
        assert sp.simplify(E_wr.subs(candidate)) == 0
spur_res = sp.factor(E_wr.subs(spur))
assert sp.cancel(spur_res - 16*dv*m_par*r*(3*dv-2)/(-dv*m_par + 4*dv*r - 2*m_par)**2) == 0
print("Radial residual of q = -p candidate:", spur_res)
print("Only the Schwarzschild-connected geometry passes on -2 < dv < 0.")

# x = m/r. Taylor coefficients about x = 0 from logarithmic derivatives.
# These expressions apply on the physical exterior branch, including dv = 0.
gamma_ex = sp.simplify((1 + 1/q_e - 1/p_e).subs(phys))
beta_ex = sp.simplify((1 + (1/q_e - 1/p_e)/4).subs(phys))
assert sp.simplify(gamma_ex - gamma_lin) == 0
assert sp.simplify(4*beta_ex - gamma_ex - 3) == 0
assert all(v.subs(dv, 0) == 2 for v in phys.values())
print("Static PPN coefficients gamma =", gamma_ex, "and beta =", beta_ex)
print("The isotropic representation with real p and q requires dv <= 2/3.")

