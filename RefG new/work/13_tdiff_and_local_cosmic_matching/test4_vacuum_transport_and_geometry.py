"""Module 13. Consequences of the Module 12 action with no additional fields.

The phase equation controls transport of excitation. The metric equations
test static matching and energy transfer. Local examples distinguish a
prescribed static profile from slow evolution at zero phase charge.
"""
import math

import sympy as sp

if not __debug__:
    raise RuntimeError("Run without -O so that the checks are active.")


def zero(expr):
    residual = sp.factor(sp.simplify(expr))
    assert residual == 0, residual


# For u_mu = -theta_,mu/sqrt(2X), J^mu = -P_X grad^mu(theta) = n u^mu.
# Linearize n at zero excitation, including a varying phase minimum.
P2, X, X00, delta, z = sp.symbols("P2 X X00 delta z", positive=True)
a, h = sp.symbols("a h", real=True)
x0 = X00 * sp.exp(2 * a * h * z)
P = P2 * (X - x0)**2 / 2
n = sp.diff(P, X) * sp.sqrt(2 * X)
n_path = n.subs(X, x0 * (1 + z * delta))
zero(n_path.subs(z, 0))
zero(sp.diff(n_path, z).subs(z, 0) - sp.sqrt(2) * P2 * X00**sp.Rational(3, 2) * delta)
zero((2 * X * sp.diff(P, X) - P + P).subs(X, x0 * (1 + delta))
     - 2 * P2 * x0**2 * delta * (1 + delta))

# PG equilibrium has zero current despite u^R < 0. Its first-order
# equation for delta epsilon is independent of metric and velocity changes
# multiplying the zero background current. T,R and m have length units.
T, R, m = sp.symbols("T R m", positive=True)
speed = sp.sqrt(2 * m / R)
u = sp.Matrix([1, -speed])
g_pg = sp.Matrix([[-1 + speed**2, speed], [speed, 1]])
zero(g_pg.det() + 1)
assert g_pg * u == sp.Matrix([-1, 0])
ri = (R**sp.Rational(3, 2) + 3 * sp.sqrt(2 * m) * T / 2)**sp.Rational(2, 3)
zero(sp.diff(ri, T) - speed * sp.diff(ri, R))
profile = sp.Function("E")
amplitude = (ri / R)**sp.Rational(3, 2)
perturbation = amplitude * profile(ri)
zero(perturbation.subs(T, 0) - profile(R))
zero(sp.diff(R**2 * perturbation, T) - sp.diff(R**2 * speed * perturbation, R))
zero(R**2 * amplitude - ri**2 * sp.diff(ri, R))
zero(sp.diff(R**2 * speed * R**(-sp.Rational(3, 2)), R))
print("[PASS] PG phase transport for arbitrary radial data, initial trace and shell charge.")

# A smooth phase has zero projected vorticity. Check all independent
# components of u wedge du for a general, position-dependent multiplier.
coords = sp.symbols("t x y w", real=True)
phase = sp.Function("theta")(*coords)
factor = sp.Function("h")(*coords)
oneform = [-factor * sp.diff(phase, x) for x in coords]


def curl(i, j):
    return sp.diff(oneform[j], coords[i]) - sp.diff(oneform[i], coords[j])


for i, j, k in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)):
    zero(oneform[i] * curl(j, k) + oneform[j] * curl(k, i) + oneform[k] * curl(i, j))
print("[PASS] Smooth timelike phase: u wedge du = 0. Winding and defects require separate data.")


def mixed_ricci_block(metric, coordinates, full=False):
    """Compute mixed Ricci components from the 4D connection."""
    inv = metric.inv()
    d = range(4)
    gamma = [[[sum(inv[i, l] * (sp.diff(metric[l, k], coordinates[j])
                                + sp.diff(metric[j, l], coordinates[k])
                                - sp.diff(metric[j, k], coordinates[l])) for l in d) / 2
               for k in d] for j in d] for i in d]
    trace = [sum(gamma[l][l][k] for l in d) for k in d]

    def ricci(i, j):
        return sum(sp.diff(gamma[k][i][j], coordinates[k])
                   - sp.diff(gamma[k][i][k], coordinates[j])
                   + gamma[k][i][j] * trace[k]
                   - sum(gamma[l][i][k] * gamma[k][j][l] for l in d) for k in d)

    if full:
        return inv * sp.Matrix(4, 4, ricci)
    return inv[:2, :2] * sp.Matrix(2, 2, ricci)


# Trace terms cancel in the mixed diagonal difference and off-diagonal.
t, v, ang, az = sp.symbols("t v ang az")
alpha = sp.Function("alpha", positive=True)(R)
D = sp.Function("D", positive=True)(R)
sphere = (R**2, R**2 * sp.sin(ang)**2)
static = sp.diag(-alpha**2, D**-2, *sphere)
ric = mixed_ricci_block(static, (t, R, ang, az))
difference = ric[1, 1] - ric[0, 0]
zero(difference - 2 * D**2 / R * sp.diff(sp.log(alpha / D), R))
zero(difference.subs(alpha, D).doit())
zero(ric[1, 0])
print("[PASS] Static geometry: G^R_R - G^t_t = 2 D^2/R d_R ln(alpha/D), G^R_t = 0.")

# At a finite first zero a resting phase fixes its Killing frequency.
edge, slope, frequency = sp.symbols("edge slope frequency", positive=True)
phase_grad = sp.Matrix([frequency, slope])
kinetic = -phase_grad.dot(static[:2, :2].inv() * phase_grad) / 2
at_edge = sp.solve(sp.Eq(kinetic.subs({slope: 0, alpha: edge}), X00), frequency)[0]
outside = sp.solve(sp.Eq(kinetic.subs(frequency, at_edge), X00), slope**2)[0]
zero(D**2 * outside - 2 * X00 * (edge**2 / alpha**2 - 1))
increase = sp.Symbol("increase", positive=True)
assert sp.factor(outside.subs(alpha, edge + increase)).is_negative
print("[PASS] A finite first zero cannot continue into the specified stationary vacuum.")

# In the same metric, write x=phi/M_Pl. For p=alpha D R^2, w=alpha R^2/D,
# (p x')' - m_q^2 w x = w alpha_q M^4 epsilon/M_Pl^2.
# The Wronskian with a homogeneous solution isolates the source sign.
p = alpha * D * R**2
w = alpha * R**2 / D
x = sp.Function("x")(R)
u0 = sp.Function("u0")(R)
mq = sp.Symbol("m_q", positive=True)
radial_box = sp.diff(sp.sqrt(-static.det()) * static.inv()[1, 1]
                     * sp.diff(x, R), R) / sp.sqrt(-static.det())
zero(w * radial_box - sp.diff(p * sp.diff(x, R), R))


def radial_operator(y):
    return sp.diff(p * sp.diff(y, R), R) - mq**2 * w * y


wronskian = p * (u0 * sp.diff(x, R) - x * sp.diff(u0, R))
zero(sp.diff(wronskian, R) - u0 * radial_operator(x) + x * radial_operator(u0))
zero(sp.diff(x / u0, R) - wronskian / (p * u0**2))
# The radial modulus alone contributes D^2 phi'^2 to rho + p_r.
phi_grad, V = sp.symbols("phi_grad V", real=True)
grad = sp.Matrix([0, phi_grad])
g2 = static[:2, :2]
stress_x = g2.inv() * (grad * grad.T - g2 * (D**2 * phi_grad**2 / 2 + V))
zero(stress_x[1, 1] - stress_x[0, 0] - D**2 * phi_grad**2)
print("[PASS] Static modulus operator, Wronskian sign identity and gradient source.")

# Ingoing null time v. The mass derivative here is at fixed areal radius.
psi = sp.Function("psi")(v, R)
mass = sp.Function("m")(v, R)
F = 1 - 2 * mass / R
null_block = sp.Matrix([[-sp.exp(2 * psi) * F, sp.exp(psi)], [sp.exp(psi), 0]])
ingoing = sp.diag(null_block, *sphere)
rv = mixed_ricci_block(ingoing, (v, R, ang, az), full=True)
zero(rv[1, 0] - 2 * sp.diff(mass, v) / R**2)
g_vv_mixed = rv[0, 0] - sp.trace(rv)/2
zero(g_vv_mixed + 2*sp.diff(mass, R)/R**2)
tv, tr, hv, hr, px, L = sp.symbols("theta_v theta_R phi_v phi_R P_X L", real=True)
grad_theta, grad_phi = sp.Matrix([tv, tr]), sp.Matrix([hv, hr])
stress = px * grad_theta * grad_theta.T + grad_phi * grad_phi.T + L * null_block
flux = sp.simplify((null_block.inv() * stress)[1, 0])
zero(flux - (sp.exp(-psi) * (px * tv**2 + hv**2) + F * (px * tr * tv + hr * hv)))
zero(flux.subs(mass, R/2) - sp.exp(-psi) * (px * tv**2 + hv**2))

# Spherical inventory on an ingoing null slice, including the modulus.
kinetic = -(grad_theta.T * null_block.inv() * grad_theta)[0]/2
pressure, potential = sp.symbols("P_phase V_mod", real=True)
matter_L = pressure - (grad_phi.T * null_block.inv() * grad_phi)[0]/2 - potential
radial_density = -(null_block.inv() * stress)[0, 0].subs(L, matter_L)
positive_form = kinetic*px - pressure + potential + F*(px*tr**2 + hr**2)/2
zero(radial_density - positive_form)
zero((X*sp.diff(P, X) - P).subs(X, x0*(1+delta)) - P2*x0**2*delta*(1+delta/2))

# Derivative along a simple outer marginal sphere R_H(v)=2m(v,R_H).
r_h = sp.Function("R_H")(v)
horizon_constraint = r_h - 2*mass.subs(R, r_h)
# Hold R_H fixed for the partial derivative before evaluating it at v.
time_arg = sp.Dummy("time_arg")
m_vh = sp.Subs(sp.diff(mass.func(time_arg, r_h), time_arg), time_arg, v)
m_rh = sp.diff(mass, R).subs(R, r_h)
horizon_rate = m_vh/(1 - 2*m_rh)
zero(sp.diff(horizon_constraint, v).subs(sp.diff(r_h, v), 2*horizon_rate))
print("[PASS] Ingoing geometry: radial inventory, flux and moving marginal surface.")

# First-order backreaction of a finite excitation about Module 12.
# Derive all components for an arbitrary PG shift S, before linearizing.
S = sp.Function("S")(T, R)
pg4 = sp.diag(sp.Matrix([[S**2 - 1, S], [S, 1]]), *sphere)
curvature = mixed_ricci_block(pg4, (T, R, ang, az), full=True)
einstein = curvature - sp.eye(4) * sp.trace(curvature) / 2
pg_mass = R * S**2 / 2
gtt = -2 * sp.diff(pg_mass, R) / R**2
grt = 2 * sp.diff(pg_mass, T) / R**2
grr = gtt + 2 * sp.diff(S, T) / R
gangle = grr + R * sp.diff(grr, R) / 2
expected = sp.diag(gtt, grr, gangle, gangle)
expected[1, 0] = grt
for term in einstein - expected:
    zero(term)

# A geometrical mass increment mu is advected by the background.
# A pulse can be specified by its cumulative initial mass profile.
mu = sp.Function("mu")(ri)
dS = mu / (R * speed)
zero(R * speed**2 / 2 - m)
zero(sp.diff(mu, T) - speed * sp.diff(mu, R))
zero(sp.diff(pg_mass.subs(S, speed + z*dS), z).subs(z, 0) - mu)
zero(-2 * sp.diff(mu, R) / R**2 + 2 * sp.diff(dS, T) / R)
# With E_i(s) = mu'(s)/(4 pi G M(0)^4 s^2), both independent
# equations reduce to the same initial-profile identity.
label = sp.Symbol("label", positive=True)
initial_derivative = sp.diff(sp.Function("mu")(label), label).subs(label, ri)
zero(sp.diff(mu, R) - R**2 * amplitude * initial_derivative / ri**2)
zero(sp.diff(mu, T) - R**2 * speed * amplitude * initial_derivative / ri**2)

# Reconstruct the phase by transport once the sourced modulus is solved.
pi_T, pi_R = sp.symbols("pi_T pi_R", real=True)
dphase = sp.sqrt(2 * X00) * sp.Matrix([1 + z * pi_T, z * pi_R])
X_dyn = -dphase.dot(pg4[:2, :2].inv() * dphase) / 2
first = sp.diff(X_dyn.subs(S, speed + z*dS) / x0 - 1, z).subs(z, 0)
zero(first - 2*(pi_T - speed*pi_R - a*h))
# At x=0 the modulus stress starts at second order. The linear stress
# is fixed by the phase enthalpy, including the sign of its inward flux.
pressure_path = P.subs(X, x0 * (1 + z * delta))
px_path = sp.diff(P, X).subs(X, x0 * (1 + z * delta))
zero(sp.diff(pressure_path, z).subs(z, 0))
linear_stress = (pg4[:2, :2].inv().subs(S, speed) * dphase.subs(z, 0)
                 * dphase.subs(z, 0).T * sp.diff(px_path, z).subs(z, 0))
for term in linear_stress - 2*P2*X00**2*delta*sp.Matrix([[-1, 0], [speed, 0]]):
    zero(term)

# Smooth onset and end for shells initially in [8m,18m].
q = sp.Symbol("q", real=True)
cumulative = 10*q**3 - 15*q**4 + 6*q**5
zero(sp.diff(cumulative, q) - 30*q**2*(1-q)**2)
q_at_R = (ri**sp.Rational(3, 2) - (8*m)**sp.Rational(3, 2)) / (
    (18*m)**sp.Rational(3, 2) - (8*m)**sp.Rational(3, 2))
for time_m, fraction, mass_fraction in ((28, 0, 0), (66, sp.S.Half, sp.S.Half), (104, 1, 1)):
    zero(q_at_R.subs({R: 2*m, T: time_m*m/3}) - fraction)
    zero(cumulative.subs(q, fraction) - mass_fraction)
zero(sp.integrate(sp.diff(cumulative, q), (q, 0, 1)) - 1)
print("[PASS] First-order PG mass, all metric components and finite pulse through R=2m.")

# Module 01 inputs. These are separate terms of a weak-field expansion:
# a vacuum 1PN reference and a first-order Newtonian envelope perturbation.
G, c, solar, au = 6.67430e-11, 299792458., 1.98847e30, 1.495978707e11
ev, hbar = 1.602176634e-19, 1.054571817e-34
rg = G * solar / c**2
semi, ecc, period = .38709893 * au, .20563069, 87.9691 * 86400.
century, arcseconds = 36525 * 86400., 180 * 3600 / math.pi
vacuum = 6 * math.pi * rg / (semi * (1 - ecc**2)) * century / period * arcseconds
assert abs(vacuum - 42.98) < .005
print(f"Mercury vacuum 1PN reference = {vacuum:.2f} arcsec/century")
for scale in (8.5, 200.):
    rho_star = (ev * scale)**4 / (hbar**3 * c**5)
    coefficient = 2 * rg * rho_star
    precession = -G * coefficient * period * math.sqrt(1 - ecc**2) / semi * century * arcseconds
    # For rho=A/R the extra inward acceleration is 2 pi G A.
    extra_g = 2 * math.pi * G * coefficient
    zero_order = -extra_g * period / (2 * math.pi * semi) * math.sqrt(1 - ecc**2)
    assert math.isclose(precession, zero_order * century * arcseconds, rel_tol=2e-15)
    # Contribution from the phase alone between Mercury's a and 1 AU.
    # No assumed clock normalization at infinity or surface of the Sun.
    shell_change = 4 * math.pi * G * coefficient * (au - semi) / c**2
    print(f"{scale:g} eV A/R: Mercury shift = {precession:.9g} arcsec/century, "
          f"delta ln(alpha/D) = {shell_change:.9g}")
    assert precession < 0 < shell_change
    if scale == 8.5:
        assert math.isclose(precession, -1.99594397e-8, rel_tol=1e-8)
        assert math.isclose(shell_change, 3.06047341e-24, rel_tol=1e-8)
        low = (precession, shell_change)
    else:
        for high, ref in zip((precession, shell_change), low):
            assert math.isclose(high / ref, (scale / 8.5)**4, rel_tol=2e-14)

# Frozen inputs from v6/branch_history.json, minus_none_2p71. The h and
# omega_in entries come from the matching 'inside' vector in
# v6/analysis/verification_summary.json. No likelihood is fitted here.
x_in, x_today = 1.798715207182586, 2.1798800266356526
coupling, M_today = -0.05192158375535949, 8.496558187189319
B0, h_today, omega_in = 0.2573447046114627, 0.6786538578382766, 0.12089458929087324
pc = 3.08567758149e16
H0 = h_today * 100e3 / (1e6 * pc)
rho_today = B0 * 3 * H0**2 / (8 * math.pi * G)
ratio = rho_today / ((ev * M_today)**4 / (hbar**3 * c**5))
eps_today = 2 * ratio / (1 + math.sqrt(1 + 3 * ratio))
omega_today = h_today**2 * B0
omega_transport = (omega_in * math.exp(coupling * (x_today - x_in))
                   * (1 + .75 * eps_today) / math.sqrt(1 + eps_today))
assert math.isclose(omega_today, omega_transport, rel_tol=1e-10)
cs_today = c * math.sqrt(eps_today / (2 + 3 * eps_today))
M_at_zero = M_today * math.exp(-coupling * x_today)
X0_ratio = math.exp(2 * coupling * x_today)
assert math.isclose(M_at_zero * math.sqrt(X0_ratio), M_today, rel_tol=2e-15)
assert coupling < 0 < x_today and M_at_zero > M_today
log_floor = x_today**2 / (2 * math.log(1e4 * pc / au))
assert .1107 < log_floor < .1109
print(f"v6 near crossing: omega_sub,0={omega_today:.9g}, rho={rho_today:.8g} kg/m^3, "
      f"cs={cs_today:.7g} m/s, M(0)={M_at_zero:.7g} eV, X0(today)/X00={X0_ratio:.7g}")
print(f"Static trial over 1 AU to 10 kpc: delta ln(alpha/D) >= {log_floor:.8g}")

# The same archived history supplies exchange_today = Q/(H rho_sub).
# mhat = m_q/H0 is params[3] in the matching 'inside' vector above.
# All KG residuals below use (Box x - m_q^2 x - alpha_q sigma/M_Pl^2)/H0^2,
# with sigma = rho_sub - 3 P_sub. Densities in ratios use common units.
mhat = 0.9109659326553392
exchange_today = 0.023944884453970517
w_today = eps_today / (4 + 3*eps_today)
trace_fraction = B0 * (1 - 3*w_today)
mass_term = mhat**2 * x_today
source_term = 3 * coupling * trace_fraction
frozen_empty = -mass_term
frozen_cosmic = -mass_term - source_term
balance_fraction = -mass_term / (3*coupling)
assert math.isclose(frozen_empty, -1.80899291, rel_tol=1e-8)
assert math.isclose(frozen_cosmic, -1.76890767, rel_tol=1e-8)
assert math.isclose(balance_fraction / trace_fraction, 45.1286604, rel_tol=1e-8)
assert abs(frozen_empty - 3*coupling*balance_fraction) < 1e-14
# At x=0 and zero excitation both the potential and its slope vanish.
# Balancing the source at x_today would still leave stress in the metric.
xc = sp.Symbol("x_c", real=True)
potential = mq**2 * xc**2 / 2  # V/M_Pl^2
zero(potential.subs(xc, 0))
zero(sp.diff(potential, xc).subs(xc, 0))
print(f"Frozen KG / H0^2: zero charge {frozen_empty:.9g}, cosmic trace "
      f"{frozen_cosmic:.9g}, balance at sigma/rho_crit={balance_fraction:.9g}.")

# Cosmic proper time derivatives at the sample epoch, E=1.
xp = exchange_today / (coupling * (1 - 3*w_today))
xdd_H2 = -3*xp - mass_term - source_term  # x_ddot / H0^2, not d^2x/d(ln a)^2
kinetic_fraction, potential_fraction = xp**2 / 6, (mhat*x_today)**2 / 6
assert math.isclose(xp, -.461174, rel_tol=1e-8)
assert math.isclose(xdd_H2, -.385385674, rel_tol=1e-8)
assert math.isclose(kinetic_fraction, .03544691, rel_tol=1e-7)
assert math.isclose(potential_fraction, .65723125, rel_tol=1e-8)
year = 365.25 * 86400
dx_year = xp * H0 * year
H_au = H0 * au / c
print(f"Cosmic sample: x_dot/H0={xp:.9g}, x_ddot/H0^2={xdd_H2:.9g}, "
      f"K={kinetic_fraction:.9g}, W={potential_fraction:.9g}.")
print(f"One-year linear drifts: x {dx_year:.8g}, ln M {coupling*dx_year:.8g}, "
      f"ln rho_* {4*coupling*dx_year:.8g}. W(H0 AU/c)^2={potential_fraction*H_au**2:.8g}.")

# Exact zero-current condition. In a general spherical slicing the future
# root of the phase equation X=X0(x) can be imposed locally up to caustics.
# It removes the phase stress and source even with a varying modulus.
lapse, radial = sp.symbols("N radial", positive=True)
shift, theta_R = sp.symbols("shift theta_R", real=True)
slice_metric = sp.Matrix([[-lapse**2 + radial*shift**2, radial*shift],
                          [radial*shift, radial]])
minimum = X00 * sp.exp(2*a*xc)
theta_T = shift*theta_R + lapse*sp.sqrt(2*minimum + theta_R**2/radial)
gradient = sp.Matrix([theta_T, theta_R])
X_eikonal = -gradient.dot(slice_metric.inv() * gradient) / 2
zero(X_eikonal - minimum)
phase_P = P2 * (X - minimum)**2 / 2
for expr in (phase_P, sp.diff(phase_P, X), sp.diff(phase_P, xc)):
    zero(expr.subs(X, minimum))
print("[PASS] Local eikonal condition gives P=P_X=P_x=0 for a varying modulus.")

# Slow evolution in a fixed Schwarzschild exterior, with c=1. To first
# order let x=xc+rate*U, U=t+h(R). The regular-centre condition fixes C=0
# for a static star. A regular future horizon fixes C=(2m)^2 instead.
rs = 2*m
f = 1 - rs/R
C, rate, accel = sp.symbols("C rate accel", real=True)
h_prime = C / (R**2 * f)
zero(sp.diff(R**2 * f * h_prime, R))
zero(h_prime.subs(C, 0))
# v=t+R+rs ln(R/rs - 1). The derivative below is at fixed v.
radial_at_v = sp.cancel(h_prime - 1/f)
zero(sp.limit((R-rs)*radial_at_v, R, rs) - (C-rs**2)/rs)
U_bh = v - R - rs*sp.log(R/rs)
zero(sp.diff(U_bh, R) - radial_at_v.subs(C, rs**2))
zero(sp.diff(U_bh, R).subs(R, rs) + 2)
K_bh = sum((rs/R)**i for i in range(4))
zero((1/f - f*h_prime**2).subs(C, rs**2) - K_bh)
zero(K_bh.subs(R, rs) - 4)
# The modulus flux alone gives d_v m = 4 pi G R^2 T^R_v to quadratic
# order. Use M_Pl^2 = 1/(8 pi G) and the previously derived flux identity.
flux_bh = flux.subs({px: 0, psi: 0, mass: m, hv: rate, hr: rate*sp.diff(U_bh, R)})
zero(R**2 * flux_bh / 2 - 2*m**2*rate**2)

# In PG coordinates U=T+H(R), H'=h'-sqrt(2m/R)/f. Take
# theta/sqrt(2 X0(xc)) = T + a*rate*(T^2/2 + F(R)), F'=-H/speed.
# The correction is the first-order expansion of the eikonal equation.
H = sp.Function("H")(R)
F_roll = sp.Function("F_roll")(R)
trial = T + a*rate*(T**2/2 + F_roll)
trial_grad = sp.Matrix([sp.diff(trial, T), sp.diff(trial, R)])
ratio_pg = -trial_grad.dot(g_pg.inv()*trial_grad) * sp.exp(-2*a*rate*(T+H))
zero(ratio_pg.subs(rate, 0) - 1)
zero(sp.diff(ratio_pg, rate).subs(rate, 0).subs(sp.diff(F_roll, R), -H/speed))
for constant in (0, rs**2):
    H_prime = (constant/R**2 - speed) / f
    zero(R**2 * (speed + f*H_prime) - constant)
    zero(1 - 2*speed*H_prime - f*H_prime**2 - (1 - constant**2/R**4)/f)
print("[PASS] Stellar and horizon boundary data, leading modulus flux and PG phase correction.")

# Include the second-order particular response on the same exterior.
# For U=t or the regular ingoing solution, K=-(grad U)^2, Box U=0.
# No phase charge is supplied here. The stellar integration constant
# requires interior data. Regularity fixes the horizon constant.
Y = sp.Function("Y")(R)
J_star = R**3/3 + rs*R**2/2 + rs**2*R + rs**3*sp.log(R/rs - 1)
J_bh = R**3/3 + rs*R**2/2 + rs**2*R + rs**3*sp.log(R/rs)
Y_flux_bh = mq**2*xc*(R**3-rs**3)/3 + accel*(J_bh-J_bh.subs(R, rs))
zero(sp.limit(Y_flux_bh / (R**2*f), R, rs) - rs*(mq**2*xc+4*accel))
for time, U, K, Y_flux in (
    (t, t, 1/f, mq**2*xc*R**3/3 + accel*J_star + sp.Symbol("C_star")),
    (v, U_bh, K_bh, Y_flux_bh),
):
    zero(sp.diff(Y_flux, R) - R**2*(mq**2*xc + accel*K))
    trial_x = xc + rate*U + accel*U**2/2 + Y
    # Compute Box using the diagonal Schwarzschild or ingoing null metric.
    time_part = (-sp.diff(trial_x, time, 2)/f if time == t else
                 2*sp.diff(trial_x, time, R) + 2*sp.diff(trial_x, time)/R)
    radial_flux = R**2*f*sp.diff(trial_x, R)
    box_trial = time_part + sp.diff(radial_flux.subs(sp.diff(Y, R), Y_flux/(R**2*f)), R)/R**2
    # The residual -m_q^2*(trial_x-xc) starts at cubic order in H0 on a
    # fixed patch if rate,m_q=O(H0) and accel,Y=O(H0^2).
    zero(box_trial - mq**2*xc)
particular_au = (mass_term + xdd_H2) * H_au**2 / 6
assert math.isclose(particular_au, 2.85787946e-31, rel_tol=1e-8)
print("[PASS] Second-order exterior modulus equation and horizon slope.")
print(f"Leading large-R particular term at 1 AU = {particular_au:.8g} "
      "(zero phase charge, before interior and outer matching).")
print("Module 13 transport and geometry checks passed.")
