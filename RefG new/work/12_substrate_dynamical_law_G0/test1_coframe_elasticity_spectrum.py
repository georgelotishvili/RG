"""G-0, test 1. Irreducible torsion and the linearized coframe spectrum.

The parity-even two-derivative action in signature (-,+,+,+) uses
L_el = -(M_Pl^2 / 2) * (c_t * t^2 + c_v * v^2 + c_a * a^2).
We verify the transformation of basis for 24 independent torsion components,
then decompose all 16 Minkowski perturbations into helicity sectors at
p = (-omega, 0, 0, k). Tests 2 and 5 treat the constraints and static branch.
"""
import sympy as sp

if not __debug__:
    raise RuntimeError("Run this script without -O to enable the checks.")

print("=" * 80)
print("PART 1: EXACT IRREDUCIBLE ELASTIC STRAIN DECOMPOSITION IN 4D")
print("=" * 80)

# Build symbolic 4D torsion T_{lam mu nu} = -T_{lam nu mu} on flat metric eta = diag(-1,1,1,1)
eta = sp.diag(-1, 1, 1, 1)
eta_inv = eta

# Independent components T_{l m n} with m < n.
T_dn = [[[sp.Integer(0) for _ in range(4)] for _ in range(4)] for _ in range(4)]
for l in range(4):
    for m in range(4):
        for n in range(m + 1, 4):
            val = sp.Symbol(f"T{l}{m}{n}", real=True)
            T_dn[l][m][n] = val
            T_dn[l][n][m] = -val

# T^l_{mn} = eta^{lk} T_{kmn}
# v_mu = T^rho_{rho mu} = sum_r eta^{rr} T_{r r mu}
v_dn = [sum(eta_inv[r, r] * T_dn[r][r][m] for r in range(4)) for m in range(4)]
v2 = sum(eta_inv[m, m] * v_dn[m]**2 for m in range(4))

# Standard 4D Levi-Civita epsilon_{0123} = +1 (with det eta = -1, eps^{0123} = -1)
def levi_civita(i, j, k, l):
    arr = [i, j, k, l]
    if len(set(arr)) < 4:
        return 0
    inv = sum(1 for a in range(4) for b in range(a + 1, 4) if arr[a] > arr[b])
    return 1 if inv % 2 == 0 else -1

# a_mu = (1/6) eps_{mu nu rho sig} T^{nu rho sig}
# where T^{nu rho sig} = eta^{nn} eta^{rr} eta^{ss} T_{n r s}
a_dn = [sp.Integer(0)] * 4
for m in range(4):
    s = sp.Integer(0)
    for n in range(4):
        for r in range(4):
            for sg in range(4):
                lc = levi_civita(m, n, r, sg)
                if lc:
                    s += lc * eta_inv[n, n] * eta_inv[r, r] * eta_inv[sg, sg] * T_dn[n][r][sg]
    a_dn[m] = sp.Rational(1, 6) * s
a2 = sum(eta_inv[m, m] * a_dn[m]**2 for m in range(4))

# t_{l m n} = (1/2)(T_{l m n} + T_{m l n}) + (1/6)(eta_{n l} v_m + eta_{n m} v_l) - (1/3) eta_{l m} v_n
t_dn = [[[sp.Rational(1, 2) * (T_dn[l][m][n] + T_dn[m][l][n])
          + sp.Rational(1, 6) * (eta[n, l] * v_dn[m] + eta[n, m] * v_dn[l])
          - sp.Rational(1, 3) * eta[l, m] * v_dn[n]
          for n in range(4)] for m in range(4)] for l in range(4)]
t2 = sum(eta_inv[l, l] * eta_inv[m, m] * eta_inv[n, n] * t_dn[l][m][n]**2
         for l in range(4) for m in range(4) for n in range(4))

# Standard invariants:
# I1 = T_{lmn} T^{lmn}, I2 = T_{lmn} T^{mln}, I3 = v_m v^m
I1 = sum(eta_inv[l, l] * eta_inv[m, m] * eta_inv[n, n] * T_dn[l][m][n]**2
         for l in range(4) for m in range(4) for n in range(4))
I2 = sum(eta_inv[l, l] * eta_inv[m, m] * eta_inv[n, n] * T_dn[l][m][n] * T_dn[m][l][n]
         for l in range(4) for m in range(4) for n in range(4))
I3 = v2

# Check Hayashi-Shirafuji / TEGR identities:
# T_TEGR = (1/4) I1 + (1/2) I2 - I3
T_TEGR = sp.Rational(1, 4) * I1 + sp.Rational(1, 2) * I2 - I3
# Express t2, a2 in terms of I1, I2, I3:
# Expected: t2 = (1/2) I1 + (1/2) I2 - (1/2) I3; a2 = -(1/18)(I1 - 2 I2) (in -+++ signature with a_m = (1/6) eps T!)
t2_check = sp.Rational(1, 2) * I1 + sp.Rational(1, 2) * I2 - sp.Rational(1, 2) * I3
a2_check = -sp.Rational(1, 18) * (I1 - 2 * I2)
assert len(I1.free_symbols) == 24
assert sp.expand(t2 - t2_check) == 0
assert sp.expand(a2 - a2_check) == 0
print("Irreducible identities hold for 24 independent torsion components.")
# Solve T_TEGR = c_t_TEGR * t2 + c_v_TEGR * v2 + c_a_TEGR * a2:
# (1/4)I1 + (1/2)I2 - I3 = ct*(1/2 I1 + 1/2 I2 - 1/2 I3) + cv*I3 + ca*(-1/18 I1 + 1/9 I2)
ct, cv, ca = sp.symbols("ct cv ca")
sol_tegr = sp.solve([
    sp.Rational(1, 2) * ct - sp.Rational(1, 18) * ca - sp.Rational(1, 4),
    sp.Rational(1, 2) * ct + sp.Rational(1, 9) * ca - sp.Rational(1, 2),
    -sp.Rational(1, 2) * ct + cv + 1
], [ct, cv, ca])
print("TEGR exact elastic moduli (signature -,+,+,+, canonical a_m = (1/6) eps T):", sol_tegr)
assert sol_tegr == {ct: sp.Rational(2, 3), cv: -sp.Rational(2, 3), ca: sp.Rational(3, 2)}
T_TEGR_from_irred = sol_tegr[ct] * t2 + sol_tegr[cv] * v2 + sol_tegr[ca] * a2
assert sp.expand(T_TEGR - T_TEGR_from_irred) == 0

print("\n" + "=" * 80)
print("PART 2. LINEARIZED SPECTRUM AROUND MINKOWSKI")
print("=" * 80)
# Perturb e^a_mu = delta^a_mu + h^a_mu (so h_{a mu} = eta_{ab} h^b_mu = s_{a mu} + b_{a mu})
# Note: g_{mu nu} = eta_{mu nu} + 2 s_{mu nu} + O(h^2), and b_{mu nu} = -b_{nu mu} is the local Lorentz twist!
# Take a plane wave proportional to exp(-i w t + i k z), i.e., d_0 -> -i w, d_3 -> i k, d_1 = d_2 = 0.
# A derivative pair in the Hermitian form contributes p_mu p_nu.
w, k = sp.symbols("w k", real=True)
p = [-w, sp.Integer(0), sp.Integer(0), k]

# Decompose h_{a mu} = s_{a mu} + b_{a mu} into exact SO(2) helicity sectors around z-axis!
# Helicity +2 / -2 (pure tensor, 2 d.o.f.): s11 = -s22 = h_plus, s12 = s21 = h_cross
# Helicity +-1 (vector sector, x and y copies with four variables each)
# Helicity 0^+ (parity-even scalar sector: s00, s03, s33, s_tr = (s11+s22)/2, b03 — 5 variables!)
# Helicity 0^- (parity-odd pseudoscalar / axial sector: b12 — 1 variable!)
# Total: 2 (tensor) + 2*4 (vector x,y) + 5 (scalar 0+) + 1 (axial 0-) = 16 components of h_{a mu}! EXACT!

hp, hx = sp.symbols("hp hx")
s01, s31, b01, b31 = sp.symbols("s01 s31 b01 b31")
s02, s32, b02, b32 = sp.symbols("s02 s32 b02 b32")
s00, s03, s33, str_, b03 = sp.symbols("s00 s03 s33 str b03")
b12 = sp.symbols("b12")

# Construct 4x4 h_{a mu} (indices down: first index frame a, second index spacetime mu)
s = sp.zeros(4, 4)
s[0, 0] = s00
s[0, 3] = s[3, 0] = s03
s[3, 3] = s33
s[1, 1] = str_ + hp
s[2, 2] = str_ - hp
s[1, 2] = s[2, 1] = hx
s[0, 1] = s[1, 0] = s01
s[3, 1] = s[1, 3] = s31
s[0, 2] = s[2, 0] = s02
s[3, 2] = s[2, 3] = s32

b = sp.zeros(4, 4)
b[0, 3] = b03; b[3, 0] = -b03
b[0, 1] = b01; b[1, 0] = -b01
b[3, 1] = b31; b[1, 3] = -b31
b[0, 2] = b02; b[2, 0] = -b02
b[3, 2] = b32; b[2, 3] = -b32
b[1, 2] = b12; b[2, 1] = -b12

h = s + b

# Torsion T_{l m n} = d_m h_{l n} - d_n h_{l m} -> i (p_m h_{l n} - p_n h_{l m})
# R = -T_TEGR + B fixes the overall sign. We check it against the tensor sector.

T_amp = [[[p[m] * h[l, n] - p[n] * h[l, m] for n in range(4)] for m in range(4)] for l in range(4)]

# Express in terms of c1, c2, c3: T_NGR = c1 I1 + c2 I2 + c3 I3
# where c1 = (1/2)ct - (1/18)ca, c2 = (1/2)ct + (1/9)ca, c3 = -(1/2)ct + cv (canonical a_m = (1/6) eps T!)
c1 = sp.Rational(1, 2) * ct - sp.Rational(1, 18) * ca
c2 = sp.Rational(1, 2) * ct + sp.Rational(1, 9) * ca
c3 = -sp.Rational(1, 2) * ct + cv

I1_lin = sum(eta_inv[l, l] * eta_inv[m, m] * eta_inv[n, n] * T_amp[l][m][n]**2
             for l in range(4) for m in range(4) for n in range(4))
I2_lin = sum(eta_inv[l, l] * eta_inv[m, m] * eta_inv[n, n] * T_amp[l][m][n] * T_amp[m][l][n]
             for l in range(4) for m in range(4) for n in range(4))
v_lin = [sum(eta_inv[r, r] * T_amp[r][r][m] for r in range(4)) for m in range(4)]
I3_lin = sum(eta_inv[m, m] * v_lin[m]**2 for m in range(4))

# L_grav = -(1/2) * (c1 I1 + c2 I2 + c3 I3)  (setting M_Pl = 1)
L_grav = sp.expand(-sp.Rational(1, 2) * (c1 * I1_lin + c2 * I2_lin + c3 * I3_lin))

def quad_matrix(expr, vars_list):
    return sp.hessian(expr, vars_list).applyfunc(sp.factor)


vectors_x = [s01, s31, b01, b31]
vectors_y = [s02, s32, b02, b32]
blocks = [[hp, hx], [b12], vectors_x, vectors_y, [s00, s03, s33, str_, b03]]
M_tens, M_ax, M_vec, M_vec_y, M_scal = [quad_matrix(L_grav, block) for block in blocks]
assert M_vec == M_vec_y
# Reconstruct the full quadratic form to exclude all cross-sector terms.
L_check = sum((sp.Matrix(block).T * matrix * sp.Matrix(block))[0] / 2
              for block, matrix in zip(blocks, (M_tens, M_ax, M_vec, M_vec_y, M_scal)))
assert sp.expand(L_grav - L_check) == 0
assert (M_tens - 3 * ct * (w**2 - k**2) * sp.eye(2)).applyfunc(sp.expand) == sp.zeros(2)
assert M_ax.subs(sol_tegr).applyfunc(sp.expand) == sp.zeros(1)
print("All 16 perturbations decouple by helicity and parity.")

print("\n--- 2A. TENSOR SECTOR (+, x) ---")
print("M_tens =", M_tens)
print("At TEGR (ct=2/3, cv=-2/3, ca=3/2):", M_tens.subs(sol_tegr))

print("\n--- 2B. AXIAL / PSEUDOSCALAR SECTOR (b12) ---")
print("M_ax =", sp.factor(M_ax[0, 0]))
print("At TEGR:", sp.simplify(M_ax[0, 0].subs(sol_tegr)))

print("\n--- 2C. VECTOR SECTOR (s01, s31, b01, b31) ---")
# delta h_{a mu} = p_mu xi_a fixes the sign of the null direction.
xi_vec = sp.Matrix([-w/2, k/2, w/2, -k/2])
assert (M_vec * xi_vec).applyfunc(sp.expand) == sp.zeros(4, 1)
# For k != 0, use xi_1 to set h13 = 0. Isolate the x copy.
h01, h31, h10 = sp.symbols("h01 h31 h10")
L_vec_gi = sp.simplify(L_grav.subs({
    **{v: 0 for v in vectors_y},
    hp: 0, hx: 0, b12: 0, s00: 0, s03: 0, s33: 0, str_: 0, b03: 0,
    s01: (h01 + h10)/2, b01: (h01 - h10)/2, s31: h31/2, b31: h31/2
}))
M_vec_gi = quad_matrix(L_vec_gi, [h01, h31, h10])
print("M_vec_gi (vars: h01, h31, h10):")
sp.pprint(M_vec_gi)
print("det(M_vec_gi) =", sp.factor(M_vec_gi.det()))

# Check which variables are non-dynamical (no w^2 term) vs dynamical!
print("\nLeading w^2 coefficients in M_vec_gi:")
sp.pprint(M_vec_gi.applyfunc(lambda e: sp.factor(sp.Poly(sp.expand(e), w).nth(2))))

# Parametrize deviations from TEGR: ct = 2/3 + dt, cv = -2/3 + dv, ca = 3/2 + da
dt, dv, da = sp.symbols("dt dv da")
sub_dev = {ct: sol_tegr[ct] + dt, cv: sol_tegr[cv] + dv, ca: sol_tegr[ca] + da}
print("\ndet(M_vec_gi) in deviations (dt, dv, da) from TEGR:")
print(" ", sp.factor(M_vec_gi.det().subs(sub_dev)))

# h10 is auxiliary in this gauge. Test 2 treats the exceptional da = 9/2 separately.
M_v_dev = sp.simplify(M_vec_gi.subs(sub_dev))
print("\nM_vec_gi in (dt, dv, da):")
sp.pprint(M_v_dev)

print("\n--- 2D. SCALAR SECTOR (s00, s03, s33, str, b03) ---")
# Diffeo shifts: delta h_{a mu} = p_mu xi_a
# xi_0: h_{00} += -w xi_0, h_{03} += k xi_0
# xi_3: h_{30} += -w xi_3, h_{33} += k xi_3
# Set gauge h_{03} = 0 (fixes xi_0) and h_{33} = 0 (fixes xi_3) -> 3 GI scalar vars: (h00, h30, str)!
# Recall h00 = s00, h03 = s03+b03, h30 = s03-b03, h33 = s33.
h00, h30 = sp.symbols("h00 h30")
L_scal_gi = sp.simplify(L_grav.subs({
    **{v: 0 for v in vectors_y},
    hp: 0, hx: 0, b12: 0, s01: 0, s31: 0, b01: 0, b31: 0,
    s00: h00, s33: 0, s03: h30/2, b03: -h30/2
}))
M_scal_gi = quad_matrix(L_scal_gi, [h00, h30, str_])
print("M_scal_gi (vars: h00, h30, str) in (dt, dv, da):")
M_s_dev = sp.simplify(M_scal_gi.subs(sub_dev))
sp.pprint(M_s_dev)
print("det(M_scal_gi) in (dt, dv, da) =", sp.factor(M_s_dev.det()))

# k = 0 extracts a coefficient of the gauge-fixed polynomial only.
# The gauge used to derive it requires k != 0.
print("\nScalar coefficient matrix evaluated at k=0 (formal):")
sp.pprint(sp.simplify(M_s_dev.subs(k, 0)))
print("Scalar gradient (w=0) matrix in (dt, dv, da):")
sp.pprint(sp.simplify(M_s_dev.subs(w, 0)))

# Also check axial mode in (dt, dv, da):
print("\nAxial M_ax in (dt, dv, da):", sp.factor(M_ax[0, 0].subs(sub_dev)))
print("Tensor M_tens[0,0] in (dt, dv, da):", sp.factor(M_tens[0, 0].subs(sub_dev)))
