"""Module 12 checks on Type 8 gravity and the Schwarzschild horizon.

R1. Vary the static scalar sector with a nonzero dust source at k != 0.
R2. Compare pure-tetrad torsion in the static isotropic and free-falling
    Painleve-Gullstrand frames, using the appropriate radius in each.
"""

import sympy as sp

if not __debug__:
    raise RuntimeError("Run this script without -O to enable the checks.")

eta = sp.diag(-1, 1, 1, 1)


def levi_civita(i, j, l, m):
    idx = [i, j, l, m]
    if len(set(idx)) < 4:
        return 0
    inv = sum(1 for p in range(4) for r in range(p + 1, 4) if idx[p] > idx[r])
    return -1 if (inv % 2) else 1


print("=" * 78)
print("R1: TYPE 8 (da = 0, dv = 2/3) — EXACT STATIC NEWTONIAN LIMIT CHECK")
print("=" * 78)
k, rho_s = sp.symbols("k rho_s", positive=True)
dv = sp.Symbol("dv", real=True)
h00, h30, str_ = sp.symbols("h00 h30 str", real=True)
p = [sp.Integer(0), sp.Integer(0), sp.Integer(0), k]  # static limit w = 0

ct = sp.Rational(2, 3)
cv = -sp.Rational(2, 3) + dv
ca = sp.Rational(3, 2)
c1 = sp.Rational(1, 2) * ct - sp.Rational(1, 18) * ca
c2 = sp.Rational(1, 2) * ct + sp.Rational(1, 9) * ca
c3 = -sp.Rational(1, 2) * ct + cv

hs = sp.zeros(4, 4)
hs[0, 0] = h00; hs[3, 0] = h30; hs[1, 1] = str_; hs[2, 2] = str_
T = [[[p[m] * hs[l, n] - p[n] * hs[l, m] for n in range(4)] for m in range(4)] for l in range(4)]
I1 = sum(eta[l, l] * eta[m, m] * eta[n, n] * T[l][m][n]**2 for l in range(4) for m in range(4) for n in range(4))
I2 = sum(eta[l, l] * eta[m, m] * eta[n, n] * T[l][m][n] * T[m][l][n] for l in range(4) for m in range(4) for n in range(4))
v = [sum(eta[r, r] * T[r][r][m] for r in range(4)) for m in range(4)]
I3 = sum(eta[m, m] * v[m]**2 for m in range(4))

L_stat = sp.expand(-sp.Rational(1, 2) * (c1 * I1 + c2 * I2 + c3 * I3)) + h00 * rho_s
eq_h00 = sp.factor(sp.diff(L_stat, h00))
eq_str = sp.factor(sp.diff(L_stat, str_))
sol_gen = sp.solve([eq_h00, eq_str], [h00, str_])
assert sp.cancel(sol_gen[h00] - rho_s * (2*dv - 1) / (k**2 * (3*dv - 2))) == 0
assert sp.cancel(sol_gen[str_] - rho_s * (dv - 1) / (k**2 * (3*dv - 2))) == 0
print(f"  For dv != 2/3, h00 = {sp.factor(sol_gen[h00])}, str = {sp.factor(sol_gen[str_])}")

# Set dv before solving. Dividing by 3*dv-2 would discard the source constraint.
eq_h00_t8 = sp.factor(eq_h00.subs(dv, sp.Rational(2, 3)))
eq_str_t8 = sp.factor(eq_str.subs(dv, sp.Rational(2, 3)))
incons = sp.simplify(eq_h00_t8 - eq_str_t8)
assert incons == rho_s
assert sp.linsolve([eq_h00_t8, eq_str_t8], [h00, str_]) == sp.EmptySet
print(f"  Type 8 requires eq_h00 - eq_str = {incons} = 0.")
print("  A nonzero static density has no linear Newtonian solution. PPN gamma is undefined.")


print("\n" + "=" * 78)
print("R2: SCHWARZSCHILD TORSION INVARIANTS AT HORIZON — STATIC vs PAINLEVE-GULLSTRAND")
print("=" * 78)
r, m = sp.symbols("r m", positive=True)

# (a) Static good Cartesian isotropic tetrad: A = (1 - m/(2r))/(1 + m/(2r)), B = (1 + m/(2r))^2
# From Theorem 4: v^2 = B^{-2} (u' + 2 wb')^2, t^2 = B^{-2} (u' - wb')^2, T_TEGR = (2/3)(t^2 - v^2)
A_iso = (1 - m / (2 * r)) / (1 + m / (2 * r))
B_iso = (1 + m / (2 * r))**2
up_s = sp.cancel(sp.diff(A_iso, r) / A_iso)
wbp_s = sp.cancel(sp.diff(B_iso, r) / B_iso)
v2_stat = sp.factor((up_s + 2 * wbp_s)**2 / B_iso**2)
t2_stat = sp.factor((up_s - wbp_s)**2 / B_iso**2)
T_stat = sp.factor(sp.Rational(2, 3) * (t2_stat - v2_stat))
# r is isotropic here. Approach r=m/2 from the exterior, R=r*B_iso -> 2m.
assert (r * B_iso).subs(r, m/2) == 2*m
for label, invariant, order in (("v^2", v2_stat, 2), ("t^2", t2_stat, 2), ("T_TEGR", T_stat, 1)):
    lead = sp.limit(invariant * (r - m/2)**order, r, m/2, dir="+")
    assert lead.is_finite and lead.is_nonzero
    print(f"  Static frame, {label} ~ ({lead}) / (r - m/2)^{order}")

# In the free-falling PG frame r is now the areal radius.
# Differentiate e^i = dx^i + sqrt(2m/r) (x^i / r) dT before restricting to the x axis.
T_c, x_c, y_c, z_c = sp.symbols("T x y z", real=True)
rr = sp.sqrt(x_c**2 + y_c**2 + z_c**2)
v_pg = sp.sqrt(2 * m / rr)
e_pg = sp.Matrix([
    [1, 0, 0, 0],
    [v_pg * x_c / rr, 1, 0, 0],
    [v_pg * y_c / rr, 0, 1, 0],
    [v_pg * z_c / rr, 0, 0, 1],
])
coords_c = [T_c, x_c, y_c, z_c]
pt = {x_c: r, y_c: 0, z_c: 0}
# Check inverse at (r, 0, 0):
e_pg_pt = sp.simplify(e_pg.subs(pt))
e_pg_inv_pt = sp.simplify(e_pg_pt.inv())
# Verify metric at (r, 0, 0):
g_pg_pt = sp.simplify(e_pg_pt.T * eta * e_pg_pt)
assert sp.simplify(g_pg_pt[0, 0] + (1 - 2 * m / r)) == 0 and sp.simplify(g_pg_pt[0, 1] - sp.sqrt(2 * m / r)) == 0 and g_pg_pt[1, 1] == 1

# Torsion T^a_{m n} = d_m e^a_n - d_n e^a_m evaluated at (r, 0, 0):
T_pg_coord = [[[sp.simplify((sp.diff(e_pg[a, n], coords_c[m]) - sp.diff(e_pg[a, m], coords_c[n])).subs(pt))
                for n in range(4)] for m in range(4)] for a in range(4)]
# Orthonormal components T_{a b c} = eta_{a d} e_b^m e_c^n T^d_{m n}:
T_pg_on = [[[sp.simplify(eta[a, a] * sum(e_pg_inv_pt[m, b] * e_pg_inv_pt[n, c] * T_pg_coord[a][m][n]
                                         for m in range(4) for n in range(4)))
             for c in range(4)] for b in range(4)] for a in range(4)]

v_pg_on = [sp.simplify(sum(eta[a, a] * T_pg_on[a][a][c] for a in range(4))) for c in range(4)]
a_pg_on = [sp.simplify(sp.Rational(1, 6) * sum(
    levi_civita(c, d, e, f) * eta[d, d] * eta[e, e] * eta[f, f] * T_pg_on[d][e][f]
    for d in range(4) for e in range(4) for f in range(4))) for c in range(4)]
I1_pg = sp.simplify(sum(eta[a, a] * eta[b, b] * eta[c, c] * T_pg_on[a][b][c]**2 for a in range(4) for b in range(4) for c in range(4)))
I2_pg = sp.simplify(sum(eta[a, a] * eta[b, b] * eta[c, c] * T_pg_on[a][b][c] * T_pg_on[b][a][c] for a in range(4) for b in range(4) for c in range(4)))
I3_pg = sp.simplify(sum(eta[c, c] * v_pg_on[c]**2 for c in range(4)))
a2_pg = sp.simplify(sum(eta[c, c] * a_pg_on[c]**2 for c in range(4)))
t2_pg = sp.simplify(sp.Rational(1, 2) * (I1_pg + I2_pg - I3_pg))
T_TEGR_pg = sp.simplify(sp.Rational(2, 3) * t2_pg - sp.Rational(2, 3) * I3_pg + sp.Rational(3, 2) * a2_pg)

print("\n  Free-falling Painleve-Gullstrand frame")
print(f"      t^2    = {t2_pg}")
print(f"      v^2    = {I3_pg}")
print(f"      a^2    = {a2_pg}")
print(f"      T_TEGR = {T_TEGR_pg}")
assert sp.simplify(t2_pg - (-9 * m / (2 * r**3))) == 0
assert sp.simplify(I3_pg - (-9 * m / (2 * r**3))) == 0
assert a2_pg == 0 and T_TEGR_pg == 0
assert all(sp.simplify(value.subs(r, 2*m) + 9/(16*m**2)) == 0 for value in (t2_pg, I3_pg))
print("  At areal radius 2m, t^2 = v^2 = -9/(16m^2) and a^2 = T_TEGR = 0.")
