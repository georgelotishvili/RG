"""Module 13. Finite Schwarzschild branches and linear radial evolution.

The finite b<0 test flow, the closed self-gravitating shell and the
perturbed transonic test flow have different boundary conditions.
There is no input fitting and no assumed conversion between the states.
"""
from math import cos, pi, sqrt

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

if not __debug__:
    raise RuntimeError("Enable assertions for these tests.")

G, c, hbar, eV = 6.67430e-11, 299792458., 1.054571817e-34, 1.602176634e-19
solar, pc, yr = 1.98847e30, 3.08567758149e16, 365.25*86400.
mass = 6.5e9*solar
rg = G*mass/c**2
a = 81.1*pc
unit = sqrt(a**3/(G*mass))
rho_star = (8.5*eV)**4/(hbar**3*c**5)
z = a*sqrt(8*pi*G*1.005*rho_star)/c


def close(actual, reference, tol=2e-10):
    np.testing.assert_allclose(actual, reference, rtol=tol, atol=0.)


# Negative Bernoulli parameter. No resting reservoir at infinity.
y, b, w = sp.symbols("y b w", real=True)
L = 4*y**3*(b*y + 2)**3/(27*(y-2)**2)
P = 2*b*y*(y-3) + y-6
assert sp.factor(sp.diff(L, y) - 8*y**2*(b*y+2)**2*P/(27*(y-2)**3)) == 0
branch = -(y-6)/(2*y*(y-3))
assert sp.factor(sp.diff(branch, y) - (y**2-12*y+18)/(2*y**2*(y-3)**2)) == 0
turn = 6 + 3*sp.sqrt(2)
b_star = -sp.Rational(1, 2) + sp.sqrt(2)/3
assert sp.simplify(branch.subs(y, turn) - b_star) == 0
assert sp.simplify(sp.diff(L, y, 2).subs({b: b_star, y: turn})) == 0
assert sp.diff(L, y, 3).subs({b: b_star, y: turn}).evalf() < 0
assert sp.expand((w+sp.Rational(2, 3))**2*(sp.Rational(1, 3)-w)
                 + w**2*(1+w) - sp.Rational(4, 27)) == 0


def ceiling2(r, offset):
    assert -1 < offset < 0 and 2 < r <= -2/offset
    return 4*r**3*(offset*r + 2)**3/(27*(r-2)**2)


def extrema(offset):
    assert -1 < offset < 0
    if offset <= float(b_star):
        return None
    local_min = 12/(1 - 6*offset + sqrt(1 + 36*offset*(1 + offset)))
    local_max = -3/(offset*local_min)
    assert 6 < local_min < float(turn) < local_max < -2/offset
    return local_min, local_max


def critical_domain(offset):
    low, high = extrema(offset)
    phi2 = ceiling2(low, offset)
    assert 0 < phi2 < ceiling2(high, offset)
    fold = brentq(lambda r: ceiling2(r, offset)-phi2, high, -2/offset)
    assert high < fold < -2/offset
    return low, high, sqrt(phi2), fold


# Real discriminant alone is insufficient. The degenerate stationary
# inflection, a maximum and the outer fold cannot pass the sonic test.
assert 1 + 36*(-.99)*.01 > 0 and extrema(-.99) is None
assert extrema(-.03) is None and extrema(float(b_star)) is None
example = -1/40
low, high, phi, fold = critical_domain(example)
close([low, high, phi**2, ceiling2(high, example), fold],
      [8., 15., 1536/125, 1625/128, 20.405514289742])
assert ceiling2(fold + .001, example) < phi**2 < ceiling2(fold - .001, example)
assert ceiling2(80., example) == 0
curvature = float(sp.diff(L, y, 2).subs({y: 8, b: -sp.Rational(1, 40)}))
slope = sqrt(2*curvature/(27*phi**2))
close(slope, sqrt(7)/108)
for r in [low-.001, low+.001]:
    rhs = 4/27*(1-phi**2/ceiling2(r, example))
    lo, hi = (-.01, 0.) if r < low else (0., .01)
    shift = brentq(lambda x: x*x*(1+x)-rhs, lo, hi, xtol=1e-15)
    close(shift/(r-low), slope, .001)
print(f"[PASS] b={example}, extrema={low:g},{high:g}, current={phi:.8g}, fold={fold:.9g}, static edge=80")

# Illustration using nominal lengths only.
offset_edge = -2*rg/(2*a)
cold_fold = critical_domain(offset_edge)[3]*rg/pc
close(cold_fold, 157.352925, 1e-8)
print(f"Static edge 162.2 pc: b={offset_edge:.9g}, critical fold at {cold_fold:.8g} pc")


# Closed Newtonian shell. The frequency is measured in units of 1/unit.
def background(s):
    return np.cos(z*(s-1))/s


d_min = cos(z)/2
assert 0 < z < pi/2 and d_min > 0
lower = d_min*(pi**2 + .5 - z**2)
second_lower = d_min*(4*pi**2 + .5 - z**2)
assert 0 < lower < 5 < 9 < second_lower
sound = unit*quad(lambda s: 1/sqrt(background(s)), 1., 2.)[0]
close([unit/yr, sound/yr], [135062.278, 166804.973], 1e-8)


def mode(lam):
    def equation(s, pair):
        return pair[1], (2/s**2 - z**2 - lam/background(s))*pair[0]
    solution = solve_ivp(equation, (1., 2.), [0., 1.], method="DOP853",
                         rtol=2e-12, atol=1e-15, dense_output=True)
    assert solution.success
    return solution


lam = brentq(lambda value: mode(value).y[0, -1], 5., 9., xtol=1e-13)
period = 2*pi*unit/sqrt(lam)
close([lower, lam, period/yr], [4.754213335, 6.89145374334, 323264.87346], 1e-8)
profile = mode(lam)
s = np.linspace(1., 2., 501)
assert np.min(profile.sol(s[1:-1])[0]) > 0 and abs(profile.y[0, -1]) < 1e-11
# Independent symmetric discretization of the weighted eigenproblem.
errors = []
for cells in (256, 512, 1024):
    nodes = 1 + np.arange(1, cells)/cells
    d = background(nodes)
    diag = d*(2*cells**2 + 2/nodes**2 - z**2)
    off = -cells**2*np.sqrt(d[:-1]*d[1:])
    discrete = eigh_tridiagonal(diag, off, eigvals_only=True, select="i", select_range=(0, 0))[0]
    errors.append(abs(lam - discrete))
assert np.allclose(np.array(errors[:-1])/errors[1:], 4., rtol=.003, atol=0.)
assert errors[-1] < 6e-6
# Time-resolved single-mode solution. Potential and kinetic coefficients
# are evaluated separately. Vanishing endpoint Y gives zero flux there.
def energy_terms(s):
    value, slope = profile.sol(s)
    return (slope + value/s)**2 - z**2*value**2, value**2/background(s)


spring, inertia = [quad(lambda s: energy_terms(s)[i], 1., 2., epsabs=1e-13)[0] for i in (0, 1)]
close(spring, lam*inertia)
traces = solve_ivp(lambda tau, state: [state[1], -lam*state[0]], (0., 2*pi/sqrt(lam)),
                   [1., 0.], method="DOP853", t_eval=np.linspace(0., 2*pi/sqrt(lam), 101),
                   rtol=1e-12, atol=1e-14)
assert traces.success
amp, velocity = traces.y
close(amp[[0, 50, 100]], [1., -1., 1.])
close(spring*amp**2 + inertia*velocity**2, spring)
print(f"[PASS] Closed shell: local scale {unit/yr:.3f} yr, crossing {sound/yr:.3f} yr, "
      f"lambda1={lam:.10f}, period {period/yr:.3f} yr, grid errors {errors}")


# Critical inflow on a fixed Schwarzschild geometry, b=0. Contract
# g^ab + (1-1/cs^2) u^a u^b. The common weight y^2*eps remains in the PDE.
f = 1 - 2/y
coeff = -(y+2)
A = -1/f + coeff*y/((y+2)*f**2)
B = -2*coeff/((y+2)*f)
C = f + coeff*4/(y*(y+2))
assert sp.simplify(C - (1-6/y)) == 0
assert sp.simplify(B**2 - A*C - (y+3)) == 0
assert B.subs(y, 6) == 3 and C.subs(y, 6) == 0
lambda_out = C/(B+sp.sqrt(y+3))
assert sp.limit(lambda_out/(y-6), y, 6) == sp.Rational(1, 36)
# Product rule energy identity with the full variable weights.
r, t = sp.symbols("r t", real=True)
p = sp.Function("p")(t, r)
At, Bt, Ct = [sp.Function(name)(r) for name in ("A", "B", "C")]
pt, pr = sp.diff(p, t), sp.diff(p, r)
wave = sp.diff(At*pt + Bt*pr, t) + sp.diff(Bt*pt + Ct*pr, r)
energy = (-At*pt**2 + Ct*pr**2)/2
flux = Bt*pt**2 + Ct*pt*pr
assert sp.expand(sp.diff(energy, t) - sp.diff(flux, r) + pt*wave) == 0
print("[PASS] Critical test flow: conserved perturbation balance and sonic boundary sign.")

# At a finite outer radius, regard the incoming characteristic as data.
# Do not infer zero derivatives from nonpositive boundary work.
disc = sp.sqrt(y+3)
weight = 2*y
incoming = (pt + (B*pt+C*pr)/disc)/2
outgoing = (pt - (B*pt+C*pr)/disc)/2
outer_work = weight*pt*(B*pt+C*pr)
assert sp.simplify(outer_work - weight*disc*(incoming**2-outgoing**2)) == 0
assert sp.simplify(incoming.subs(pt, -lambda_out*pr)) == 0
assert sp.simplify(outer_work.subs(pr, -pt/lambda_out) + weight*disc*pt**2) == 0
assert sp.simplify(outer_work.subs(y, 6) - 36*pt**2) == 0

# Regular constant-derivative response on a finite interval. The radial
# current perturbation is constant and the work at each end is equal.
drive, drift = sp.symbols("drive drift", real=True)
radial_slope = -2*drift*(y-3)/(y-2)
assert sp.simplify(weight*(B*drift+C*radial_slope) - 36*drift) == 0
impedance = weight*disc
response = 2*impedance*drive/(impedance+36)
data = {pt: drift, pr: radial_slope}
assert sp.simplify(incoming.subs(data).subs(drift, response)-drive) == 0
assert sp.simplify(impedance*(drive**2-(response-drive)**2) - 36*response**2) == 0
print("[PASS] Finite acoustic boundary: incoming data, outgoing work and regular steady response.")
