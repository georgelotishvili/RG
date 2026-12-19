"""G-0 test 4. Spherical equations for the scalar-boundary alternative.

Assume the static Cartesian isotropic coframe A = exp(u), B = exp(wb),
a canonical scalar phi(r) with potential V(phi) and G(phi) = -xi M_Pl phi.
The standalone scalar has no additional phase or matter source here.
Compare its radial equations with bulk-detuned NGR at zero charge and V = 0.
"""
import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O to enable symbolic checks.")

print("Static spherical scalar-boundary coupling with potential V(phi)")
M_Pl, m_q = sp.symbols("M_Pl m_q", positive=True)
r = sp.symbols("r", positive=True)
u = sp.Function("u")(r)
wb = sp.Function("wb")(r)
ph = sp.Function("ph")(r)
xi = sp.symbols("xi", real=True)

up = sp.diff(u, r)
wbp = sp.diff(wb, r)
php = sp.diff(ph, r)

# Compute the four-dimensional Ricci scalar in spherical coordinates.
th = sp.symbols("th", positive=True)
coords = [sp.Symbol("t"), r, th, sp.Symbol("az")]
g = sp.diag(-sp.exp(2*u), sp.exp(2*wb), r**2*sp.exp(2*wb), r**2*sp.sin(th)**2*sp.exp(2*wb))
ginv = g.inv()
# Christoffel symbols
Gamma = [[[sp.Integer(0) for _ in range(4)] for _ in range(4)] for _ in range(4)]
for a in range(4):
    for b in range(4):
        for c in range(4):
            s = sp.Integer(0)
            for d in range(4):
                if ginv[a, d] != 0:
                    s += sp.Rational(1, 2) * ginv[a, d] * (
                        sp.diff(g[d, b], coords[c]) + sp.diff(g[d, c], coords[b]) - sp.diff(g[b, c], coords[d])
                    )
            Gamma[a][b][c] = sp.simplify(s)

# Ricci tensor diagonal components (off-diagonals are 0 by symmetry)
Ric = [sp.Integer(0)] * 4
for a in range(4):
    s = sp.Integer(0)
    for c in range(4):
        s += sp.diff(Gamma[c][a][a], coords[c]) - sp.diff(Gamma[c][a][c], coords[a])
        for d in range(4):
            s += Gamma[c][c][d]*Gamma[d][a][a] - Gamma[c][a][d]*Gamma[d][c][a]
    Ric[a] = sp.simplify(s)

R_exact = sp.simplify(sum(ginv[a, a]*Ric[a] for a in range(4)))
e_det = r**2 * sp.sin(th) * sp.exp(u + 3*wb)

# The proper Cartesian tetrad gives v_r = -(u' + 2 wb') and
# T_TEGR = (I1/4 + I2/2) - v^2 with I2 = I1/2 = (u'^2 + 2 wb'^2)/B^2.
# B_cart below is the boundary scalar, distinct from the metric factor B.
T_TEGR_cart = -2 * sp.exp(-2*wb) * wbp * (2*up + wbp)
vr_cart = -sp.exp(-2*wb) * (up + 2*wbp)
B_cart = sp.simplify(2 / (r**2 * sp.exp(u + 3*wb)) * sp.diff(r**2 * sp.exp(u + 3*wb) * vr_cart, r))
assert sp.simplify(R_exact + T_TEGR_cart - B_cart) == 0
print("[PASS] R = -T_TEGR + 2 div(v) on the static Cartesian coframe.")

# Work per unit solid angle. The boundary term in the radial action is
# -xi M_Pl phi (2 e_sph v^r)' / 2. Its derivative acts on phi after IBP.
e_sph = sp.simplify(e_det / sp.sin(th))
r2AB = r**2*sp.exp(u + wb)
bulk = up + 2*wbp
flux = sp.simplify(2*e_sph*vr_cart)
assert sp.simplify(sp.diff(flux, r) - e_sph*B_cart) == 0
V = sp.Function("V")(ph)
L_original = e_sph*(-M_Pl**2*T_TEGR_cart/2 - xi*M_Pl*ph*B_cart/2
                    - ginv[1, 1]*php**2/2 - V)
L_st = r2AB*(M_Pl**2*wbp*(2*up + wbp) - xi*M_Pl*php*bulk - php**2/2) - e_sph*V
assert sp.simplify(L_original - L_st + sp.diff(xi*M_Pl*ph*flux/2, r)) == 0


def radial_equation(lagrangian, field):
    """Euler-Lagrange residual of a first-order radial action."""
    return lagrangian.diff(field) - lagrangian.diff(field.diff(r)).diff(r)


# Keep the dimensional field phi and the full potential in the variation.
# The radial current is conserved only on intervals with zero source.
current = r2AB*(php + xi*M_Pl*bulk)
E_phi = radial_equation(L_st, ph)
assert sp.simplify(E_phi - current.diff(r) + e_sph*V.diff(ph)) == 0
print("[PASS] Q = r^2 A B [phi' + xi M_Pl (u' + 2 wb')].")
print("       The scalar equation gives Q' = r^2 A B^3 dV/dphi.")

# A nonzero mass illustrates the failure of the constant-charge ansatz.
# A nonzero constant potential also contributes to the metric equations.
L_mass = L_st.subs(V, m_q**2*ph**2/2)
assert sp.simplify(radial_equation(L_mass, ph) - current.diff(r) + e_sph*m_q**2*ph) == 0
V0 = sp.Symbol("V0", real=True)
L_massless = L_st.subs(V, 0)
assert sp.simplify(radial_equation(L_massless, ph) - current.diff(r)) == 0
assert sp.simplify(radial_equation(L_st.subs(V, V0) - L_massless, u) + e_sph*V0) == 0
print("[PASS] A quadratic potential contributes m_q^2 phi to dV/dphi.")

# For V = 0, Q is an integration constant. Select the Q = 0 branch.
# Verify both the reduced action and the two isotropic metric equations,
# varying first and substituting the charge condition afterwards.
zero_charge = sp.solve(current, php)[0]
assert sp.simplify(zero_charge + xi*M_Pl*bulk) == 0
assert sp.simplify(radial_equation(L_mass, ph).subs(php, zero_charge).doit()
                   + e_sph*m_q**2*ph) == 0
dv = sp.Symbol("dv", real=True)
L_ngr = -M_Pl**2*r2AB*(sp.Rational(2, 3)*(up - wbp)**2
                       + (dv - sp.Rational(2, 3))*bulk**2)/2
L_target = L_ngr.subs(dv, -xi**2)
assert sp.simplify(L_massless.subs(php, zero_charge) - L_target) == 0
for field in (u, wb):
    constrained = radial_equation(L_massless, field).subs(php, zero_charge).doit()
    assert sp.simplify(constrained - radial_equation(L_target, field)) == 0
print("[PASS] For V = 0 and Q = 0 the static radial action and both isotropic")
print("       metric equations agree with bulk-detuned NGR at dv = -xi^2.")
