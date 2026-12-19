"""Module 13. Conditional mass histories and finite excitation around M87*.

Check the domains and matching conditions of four calculations:
  1. Critical growth and a prescribed fraction of a moving supply.
  2. The energy stored in the b -> 0+ critical profile on a fixed metric.
  3. A small compact pulse about the zero-current PG equilibrium of Module 12.
  4. Static and moving weak-field shells on a finite radial interval.
Only the central mass and comparison lengths are taken from M87 studies.
No local substrate density or accretion duty is inferred from gas or light.
"""
from math import atan, cos, log, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad, solve_bvp, solve_ivp
from scipy.optimize import brentq

if not __debug__:
    raise RuntimeError("Run without -O so the assertions are active.")

G, c, hbar, eV = 6.67430e-11, 299792458., 1.054571817e-34, 1.602176634e-19
solar, pc, yr = 1.98847e30, 3.08567758149e16, 365.25 * 86400.
rho_unit = eV**4 / (hbar**3 * c**5)
comparison = 13.8e9 * yr
rho_trial = .3e9 * eV / (c**2 * 1e-6)
rho_star = 8.5**4 * rho_unit
kappa = 16 * pi * G**2 * rho_star / c**3   # SI, critical energy rate / M^2 at b -> 0+
m87 = 6.5e9 * solar                         # EHT VI, arXiv:1906.11243


def close(actual, expected, tol=2e-11):
    np.testing.assert_allclose(actual, expected, rtol=tol, atol=0.)


# Fixed ambient density. At the sonic minimum, the y derivative drops
# out of d ln Phi_c/d b. Check the derivative away from the tiny-b limit.
def energy_coefficient(scale, ambient):
    density = scale**4 * rho_unit
    ratio = ambient / density
    b = 2*ratio / (1 + sqrt(1 + 3*ratio))
    y = 12 / (1 - 6*b + sqrt((1 - 6*b)**2 + 48*b))
    a = b + 2/y
    phi = 2*y**2 * a**1.5 / (sqrt(27)*(1 - 2/y))
    slope = 1 - b*(1 + .75*b)/(1 + 1.5*b) * (.5/(1+b) + 1.5/a)
    return 4*pi*G**2 * density * sqrt(1+b)*phi / c**3, slope


for ambient in (0., rho_trial, .010075*rho_star):
    for scale in (8.5, 20., 200.):
        coeff, slope = energy_coefficient(scale, ambient)
        step = 1e-4
        hi = energy_coefficient(scale*(1+step), ambient)[0]
        lo = energy_coefficient(scale*(1-step), ambient)[0]
        close(log(hi/lo) / (4*log((1+step)/(1-step))), slope, 1e-8)
        assert 0 < slope <= 1
        if ambient == 0:
            close(coeff, kappa * (scale/8.5)**4)
        if ambient == rho_trial:
            assert slope > 1 - 3e-9

# tau = kappa * M_reference * (t - t_reference). The reference mass
# is the initial mass for forward tests and the final mass for backward tests.
def growth(tau, state):
    return state**2


for mass_solar, expected_gyr in [(4.3e6, 368.21719), (1e9, 1.5833339), (6.5e9, .24358983)]:
    instant = 1/(kappa * mass_solar * solar)
    close(instant/(1e9*yr), expected_gyr, 1e-7)
    exposure = comparison/instant
    history = solve_ivp(growth, (0., -exposure), [1.], method="DOP853",
                        rtol=2e-12, atol=1e-15)
    assert history.success
    initial_ratio = history.y[0, -1]
    assert 0 < initial_ratio < 1 and initial_ratio*exposure < 1
    close(initial_ratio, 1/(1+exposure))
    # A past interval longer than today's instantaneous time is possible.
    close(initial_ratio/(1 - initial_ratio*exposure), 1., 2e-9)
    print(f"{mass_solar:g} Msun: tau_inst={instant/yr/1e9:.8g} Gyr, "
          f"T/tau_inst={exposure:.8g}, initial={mass_solar*initial_ratio:.8g} Msun, "
          f"fraction for at most doubling forward={min(1., .5/exposure):.8g}")
doubling = solve_ivp(growth, (0., .5), [1.], method="DOP853", rtol=2e-12, atol=1e-15)
assert doubling.success
close(doubling.y[0, -1], 2.)
close(1/(comparison*kappa*solar), 1.14734e8, 1e-5)
print("[PASS] Critical history, finite-b slope and inverse mass integral.")

# Critical on/off intervals, with no other gains or losses. The exposure
# limit constrains the integrated rate, not the time a shell is visible.
on_time = 1/(2*kappa*m87)
duty = on_time/comparison
close([on_time/(1e6*yr), duty], [121.794916, .0088257186], 1e-7)
close(1/(1 - kappa*m87*comparison*duty), 2.)
print(f"M87* cold critical feeding: doubling in {on_time/yr/1e6:.7g} Myr, "
      f"maximum critical duty for forward doubling={duty:.7%}.")

# Full delivery of the moving cold supply is a trial, independent of the
# spherical boundary problem. Today's mass STARTS the comparison interval.
speed = 350e3
hl_coefficient = 4*pi*G**2*rho_trial/speed**3
limit = 1/(2*m87*comparison)
budget_ratio = hl_coefficient/limit
rho_max = rho_trial/budget_ratio
v_min = speed*budget_ratio**(1/3)
f_max = 1/budget_ratio
for scale in (8.5, 200., 1000.):
    critical = energy_coefficient(scale, rho_trial)[0]
    eta = hl_coefficient/critical
    lambda_max = limit/critical
    assert 0 < lambda_max < eta < 1
    close(eta/lambda_max, 8*pi*G**2*m87*comparison*rho_trial/speed**3)
    if scale == 8.5:
        close([eta, lambda_max], [.069374992, .0088257186], 1e-7)
        print(f"M87*: HL/critical={eta:.8%}, doubling limit/critical={lambda_max:.8%}")
close([budget_ratio, rho_max, v_min, f_max], [7.8605488, 6.8035781e-23, 695908.81, .12721758], 1e-7)


def delivered_growth(segments):
    """Numerically integrate M/M_i with the focusing area updated as M grows."""
    ratio = 1.
    for duration_fraction, fraction, rho, v in segments:
        def rhs(t, mass_ratio):
            radius = 2*G*m87*mass_ratio/v**2
            return comparison/m87 * fraction*pi*radius**2*rho*v
        result = solve_ivp(rhs, (0., duration_fraction), [ratio], method="DOP853",
                           rtol=2e-12, atol=1e-15)
        assert result.success
        ratio = result.y[0, -1]
    return ratio


for fraction, density, velocity in [(1., rho_max, speed), (1., rho_trial, v_min),
                                    (f_max, rho_trial, speed)]:
    close(delivered_growth([(1., fraction, density, velocity)]), 2.)
assert delivered_growth([(1., 1., rho_trial, 690e3)]) > 2
assert delivered_growth([(1., 1., rho_trial, 700e3)]) < 2
# Two speeds with equal time weights. Replacing v^-3 by <v>^-3 fails.
weighted = f_max*budget_ratio*(1 + 1/8)/2
close(delivered_growth([(.5, f_max, rho_trial, v) for v in (speed, 2*speed)]),
      1/(1 - weighted/2))
close(delivered_growth([(1/budget_ratio, 1., rho_trial, speed)]), 2.)
print(f"[PASS] M87* forward budget: factor={budget_ratio:.8g}, density<={rho_max:.8g} kg/m^3, "
      f"or speed>={v_min/1e3:.8g} km/s, or delivered fraction<={f_max:.6%}. "
      f"Full trial doubles in {comparison/budget_ratio/yr/1e9:.7g} Gyr.")

# Killing energy / c^2 on a regular Eddington time slice. On the cold
# critical solution u_R=0 in this chart and -T^t_t is the rest energy.
rg = G*m87/c**2
rh = 2*rg
rsg = c/sqrt(4*pi*G*rho_star)
rate = kappa*m87**2
close(rate*yr/solar, 26.6842, 1e-7)
print(f"M87*: rg={rg/pc:.8g} pc, Rsg={rsg/pc:.8g} pc, critical rate={rate*yr/solar:.8g} Msun/yr")


def cold_inventory(outer):
    assert outer > rh
    length2 = (outer - rh)*(outer + 5*rg)
    stock = 4*pi*rho_star*rg*length2
    integral, err = quad(lambda r: 4*pi*r*r*rho_star*(rh/r)*(1 + .75*rh/r),
                         rh, outer, epsabs=0., epsrel=1e-12)
    assert err < 1e-10 * stock
    close(stock, integral)
    close(stock/m87, length2/rsg**2)
    close(stock/rate, length2/(4*rg*c))
    return stock


# Russell et al. arXiv:1504.07633, two gas-radius comparison lengths.
# Simon et al. doi:10.1093/mnras/stad3309 use 81.1 pc per arcsec
# and estimate about 5 to 6 arcsec or larger across a range of stellar fits.
for radius_pc in (10., 120., 220., 5*81.1, 6*81.1):
    stock = cold_inventory(radius_pc*pc)
    print(f"Cold profile inside {radius_pc:.1f} pc: E/(M c^2)={stock/m87:.7g}, "
          f"initial inventory/rate={stock/rate/yr/1e6:.7g} Myr")
    if radius_pc >= 5*81.1:
        assert stock > m87
close([cold_inventory(r*pc)/m87 for r in (120., 220.)],
      [.15496243, .52084411], 2e-8)
# The two energy scales must not be identified. Here use M(x=0)
# from the same archived vector as test4, and no homogeneous phase charge.
scale_zero = 8.496558187189319 * np.exp(.05192158375535949 * 2.1798800266356526)
rho_zero = scale_zero**4 * rho_unit
left, right = 120*pc, 220*pc
span = right**1.5 - left**1.5
arrival = 2*(left**1.5 - rh**1.5)/(3*sqrt(rh)*c)
duration = 2*span/(3*sqrt(rh)*c)
pulse = 4*pi*rho_trial*left**1.5 * (2*span/3) * (16/30)
peak_E = (rho_trial/rho_zero)*(left/rh)**1.5


def shape(z):
    return 16*z**2*(1-z)**2 if 0 < z < 1 else 0.


def initial_density(r):
    return rho_trial * (left/r)**1.5 * shape((r**1.5 - left**1.5)/span)


def inward_rate(t):
    # At the fixed radius rh the background PG speed is c.
    ri = (rh**1.5 + 1.5*sqrt(rh)*c*t)**(2/3)
    return 4*pi*rh**2*c*initial_density(ri)*(ri/rh)**1.5


end = arrival + duration
mass_initial = quad(lambda r: 4*pi*r**2*initial_density(r), left, right, epsabs=0., epsrel=1e-12)[0]
mass_final = quad(inward_rate, arrival, end, epsabs=0., epsrel=1e-12)[0]
close([mass_initial, mass_final], [pulse, pulse])
close(inward_rate(arrival + duration/2), 30*pulse/(16*duration))
assert inward_rate(.9*arrival) == inward_rate(1.1*end) == 0.
assert pulse/m87 < 2e-5 and peak_E < .025
close([arrival/yr, end/yr, pulse/solar], [114595.72, 284466.12, 90434.31], 1e-7)
print(f"PG trial: M(0)={scale_zero:.8g} eV, interval={arrival/yr:.7g} to {end/yr:.7g} yr, "
      f"pulse={pulse/solar:.7g} Msun, peak={inward_rate(arrival+duration/2)*yr/solar:.7g} Msun/yr, "
      f"max E={peak_E:.7g}, mass fraction={pulse/m87:.7g}.")
print("[PASS] Specified finite pulse only. The exterior state and history of M87* remain open.")

# Static comparison at true radii, with the angular scale quoted by Simon et al.
# The integral to zero is a formal point-source model. The shell test below
# needs only a lower bound on the effective radial force at the inner edge.
inner, outer = 81.1*pc, 162.2*pc
beta = 1 + 2*(-.05)**2
k = sqrt(8*pi*G*beta*rho_star)/c


def static_fraction(radius, offset):
    z = k*radius
    mass_ratio = (cos(z) + z*sin(z) - 1 + offset*(sin(z) - z*cos(z)))/beta
    integral = quad(lambda r: 4*pi*r*rho_star*rh*(cos(k*r) + offset*sin(k*r)),
                    0., radius, epsabs=0., epsrel=1e-12)[0]
    close(mass_ratio, integral/m87)
    return mass_ratio


cutoff = -cos(k*outer)/sin(k*outer)
assert 0 < k*outer < pi/2 and cutoff < 0
for radius in (inner, outer):
    reference = (radius/rsg)**2
    regular_zero = static_fraction(radius, 0.)
    minimum = static_fraction(radius, cutoff)
    assert 0 < minimum < regular_zero < reference
    assert reference < cold_inventory(radius)/m87 < reference*(1 + 2e-5)
    print(f"{radius/pc:g} pc, formal enclosed fractions: reference={reference:.8g}, "
          f"C2=0: {regular_zero:.8g}, common first zero at 162.2 pc: {minimum:.8g}")

# M13-7 annulus. x=r/inner, u=r*epsilon/(2 G M1/c^2). Source s*x
# represents nonnegative constant ordinary density in the shell only.
z = k*inner
assert outer == 2*inner
critical_z = brentq(lambda t: t + atan(t) - pi, pi/2, pi)
critical_scale = 8.5*sqrt(critical_z/z)
close(critical_z, brentq(lambda t: sin(t) + t*cos(t), pi/2, pi))
assert 8.5 < 19.71 < critical_scale < 19.72 < 200
for a_pc, expected_scale in [(10., 56.13967), (81.1, 19.71331), (200., 12.55321)]:
    at_radius = critical_scale*sqrt(inner/(a_pc*pc))
    close(at_radius, expected_scale, 1e-6)
    kz = k*a_pc*pc*(at_radius/8.5)**2
    close(kz + atan(kz), pi)
    print(f"Static interval [{a_pc:g},{2*a_pc:g}] pc: threshold {at_radius:.7g} eV")
inner_limit = critical_z/k
close(inner_limit/pc, 436.21632, 1e-7)
print(f"At 8.5 eV a full static [a,2a] interval requires a < {inner_limit/pc:.7g} pc.")
denom = sin(z) + z*cos(z)
floor = (2*z/denom - 1)/beta
direct = quad(lambda x: x*sin(z*(2-x))/denom, 1., 2., epsabs=0., epsrel=1e-12)[0]
close(floor, 2*(inner/rsg)**2*direct)
close(floor, .04898274, 1e-6)
speed_floor = sqrt((1 + floor)/2)
density_floor = rho_star * (rh/inner) * sin(z)/denom   # only for M1 = m87
close([speed_floor, density_floor], [.72421776, 4.75920e-18], 2e-6)


def check_shell(source, inner_force, edge):
    def ode(x, state):
        return np.vstack((state[1], -z**2*state[0] - source*x))

    def boundary(first, last):
        return np.array([first[0] - first[1] - inner_force, last[0] - edge])

    grid = np.linspace(1., 2., 33)
    model = solve_bvp(ode, boundary, grid, np.zeros((2, grid.size)), tol=1e-10)
    assert model.success
    x = np.linspace(1., 2., 257)
    u, du = model.sol(x)
    assert np.all(u >= np.sin(z*(2-x))/denom - 1e-10)
    if source == 0 and inner_force == 1 and edge == 0:
        close(u[0]*rho_star*rh/inner, density_floor, 1e-9)
    shell = 2*(inner/rsg)**2 * quad(lambda t: t*model.sol(t)[0], 1., 2.)[0]
    # The effective force weights only the substrate mass by beta.
    close(u[-1] - 2*du[-1] - inner_force, beta*shell + source*7/3, 1e-9)
    return shell


close(check_shell(0., 1., 0.), floor, 1e-9)
for trial in [(.03, 1., 0.), (0., 1.002, 0.), (0., 1., .1)]:
    assert check_shell(*trial) > floor
print(f"[PASS] Static shell: minimum fraction of inner dynamical mass={floor:.8g}, "
      f"minimum circular speed ratio={speed_floor:.8g}, "
      f"inner density floor at M1=6.5e9 Msun: {density_floor:.7g} kg/m^3, "
      f"at M1=6.5e9 Msun: {floor*m87/solar:.7g} Msun. "
      f"Static threshold for [81.1,162.2] pc: {critical_scale:.8g} eV. No stellar fit.")


# Stationary Newtonian comparison. The bound uses a uniform Mach cap
# in the shell. It does not select an inflow or supply an inner solution.
def moving_floor(cap):
    reduced = z/sqrt(1 + cap**2/2)
    assert reduced + atan(reduced) < pi
    result = (2*reduced/(sin(reduced) + reduced*cos(reduced)) - 1)/beta
    # Solve H'' + reduced^2 H = 0 backwards from a simple zero. Normalize
    # the inner force to one, then integrate the comparison mass directly.
    def ode(s, state):
        height, slope, mass = state
        return [slope, -z**2*height/(1 + cap**2/2), s*height/(1 + cap**2/2)]

    comparison_ode = solve_ivp(ode, (2., 1.), [0., -1., 0.], method="DOP853",
                               rtol=2e-12, atol=1e-15)
    assert comparison_ode.success
    height, slope, negative_integral = comparison_ode.y[:, -1]
    numerical = -z**2/beta * negative_integral/(height - slope)
    close(result, numerical)
    return result


close(moving_floor(0.), floor)
subsonic_floor, slow_floor = moving_floor(1.), moving_floor(.004)
close([subsonic_floor, slow_floor], [.032246306, .048982332], 1e-7)
assert 0 < subsonic_floor < slow_floor < floor
print(f"Comparison fractions: Mach <= 1 gives {subsonic_floor:.8g}, "
      f"Mach <= 0.004 gives {slow_floor:.8g}.")


def current_floor(current, cap):
    assert cap > 0 and current >= 0
    return z**2/beta*(2*current**2/cap**2)**(1/3) * 3/5*(2**(5/3)-1)


def conserved_floor(current, cap, kd=z):
    """Use a conserved radial current in the force comparison on [a,2a]."""
    assert 0 < cap <= 1 and current >= 0 and 0 < kd < critical_z
    d = (current*cap**2/2)**(2/3)
    h = (current/cap)**(2/3)*(1 + cap**2/2)
    assert h >= 2*d
    end = cos(kd) + sin(kd)/kd
    slope = cos(kd) - kd*sin(kd)
    base = (2/end - 1)/beta
    edge_weight = (1 - 2*slope/end)/beta
    assert edge_weight > base > 0
    bound = (1 - d)*base + (h - d)*edge_weight

    # Direct integration of the lower comparison profile, including
    # nonzero outer enthalpy. Even d>1 is permitted by the proof.
    def minimum(s):
        ell = cos(kd*(s-1)) + sin(kd*(s-1))/kd
        return ((1 - d)*sin(kd*(2-s))/kd + (h - d)*ell)/end

    integrated = kd**2/beta*quad(lambda s: s*minimum(s), 1., 2.)[0]
    close(bound, integrated)
    assert bound >= base
    return bound


def steady_shell(current, cap):
    """Local IVP with no ordinary shell matter. s=r/a, H=u+j^2/(s u^2).

    Integrate u and the effective mass H-sH'. The inner values are
    prescribed. No horizon condition is imposed in this experiment.
    """
    # While u >= .9, H'' = -z^2 u and u <= H <= 1+s*j^2.
    # Therefore u >= L(s) = 1+j^2(s-1/.9^2) - z^2(1+2j^2)(s-1)^2/2.
    # L and log(s L^3) are concave. Their minima are at endpoints, so
    # neither the density floor nor the Mach cap can fail between nodes.
    ends = np.array([1., 2.])
    lower = 1 + current**2*(ends - 1/.9**2) - .5*z**2*(1 + 2*current**2)*(ends - 1)**2
    assert np.min(lower) > .9
    assert 2*current**2 < cap**2 * np.min(ends*lower**3) and 0 < cap < 1

    def ode(s, state):
        u, effective_mass = state
        mach2 = 2*current**2/(s*u**3)
        assert u > 0 and mach2 < 1
        return [(u*(1 + mach2) - effective_mass)/(s*(1 - mach2)), z**2*s*u]

    flow = solve_ivp(ode, (1., 2.), [1., 1.], method="DOP853", dense_output=True,
                     rtol=2e-12, atol=1e-15)
    assert flow.success
    # Sample the numerical solution separately from the interval proof.
    s = np.linspace(1., 2., 513)
    u, effective = flow.sol(s)
    w = current/(s*u)
    mach = w*np.sqrt(2*s/u)
    assert np.all((u > 0) & (mach < cap))
    close(s*u*w, current*np.ones_like(s))
    # Integrated Bernoulli equation, independent of the u' implementation.
    drop = quad(lambda t: flow.sol(t)[1]/t**2, 1., 2., epsabs=0., epsrel=1e-11)[0]
    close(1 + current**2 - (u[-1]/2 + w[-1]**2), drop)
    q = (effective[-1] - 1)/beta
    close(q, z**2/beta * quad(lambda t: t*flow.sol(t)[0], 1., 2.)[0])
    current_bound = current_floor(current, cap)
    assert q > max(moving_floor(cap), current_bound, conserved_floor(current, cap))
    # Use the same density and velocity as in the mass calculation.
    time_unit = inner/sqrt(G*m87/inner)

    def transit(s, sign):
        shape = flow.sol(s)[0]
        return 1/(sqrt(shape/s) + sign*sqrt(2)*current/(s*shape))

    sound_in, sound_out = [time_unit*quad(transit, 1., 2., args=(sign,))[0]
                           for sign in (1., -1.)]
    if current == 0:
        close(sound_in, sound_out)
        close(sound_in/yr, 166804.97, 1e-7)
    else:
        assert sound_in < sound_out
        advection = time_unit*quad(lambda t: t*flow.sol(t)[0]/(sqrt(2)*current), 1., 2.)[0]
        mass_rate = 4*pi*inner**2*rho_star*c*h1**1.5*current
        close(advection, q*m87/mass_rate)
        if current == critical_j:
            close([sound_in/yr, sound_out/yr, advection/yr/1e6],
                  [166250.67, 167361.92, 50.303045], 1e-7)
            print(f"Transit times in the shell: sound in/out {sound_in/yr:.2f}/{sound_out/yr:.2f} yr, "
                  f"advection {advection/yr/1e6:.7g} Myr")
    print(f"Local shell j={current:.7g}, sampled Mach max={max(mach):.7g}, "
          f"mass fraction={q:.11g}, current bound={current_bound:.8g}")
    return q


# Normalize an imposed current by the cold rate with M1 = M_star = m87.
# At this order energy and charge have a constant conversion factor.
h1 = rh/inner
critical_j = rate/(4*pi*inner**2*rho_star*c*h1**1.5)
close(critical_j, sqrt(h1))
close(conserved_floor(0., 1.), floor)
for kd in (.04, z, 1.57, 2., critical_z - 1e-4):
    for trial_current in (0., critical_j, .25, 4.):
        conserved_floor(trial_current, 1., kd)
for cap, expected in [(.004, .18214826), (.01, .09888529), (.1, .02130419), (1., .00458985)]:
    force_min = moving_floor(cap)
    current_min = current_floor(critical_j, cap)
    combined = conserved_floor(critical_j, cap)
    close(current_min, expected, 2e-6)
    close(current_min*cap**(2/3), current_floor(critical_j, 1.))
    assert combined > floor > force_min
    print(f"Mach cap {cap:g}: speed-only {force_min:.6%}, current {current_min:.6%}, "
          f"conserved comparison {combined:.6%}, best floor {max(combined, current_min):.6%}")
close(conserved_floor(critical_j, 1.), .051281465, 1e-7)
assert current_floor(critical_j, 1.) < subsonic_floor
assert current_floor(critical_j, .004) > slow_floor
q_rest = steady_shell(0., .004)
q_trial = steady_shell(critical_j*hl_coefficient/kappa, .004)
q_critical = steady_shell(critical_j, .004)
# At j=0 with these inner data, u=cos[z(s-1)] on the annulus.
close(q_rest, (cos(z) + 2*z*sin(z) - 1)/beta)
assert q_rest < q_trial < q_critical and q_critical - q_rest < 2e-6
assert steady_shell(.25, .5) > q_critical
print("[PASS] Weak-field shell and current checks. Global connection remains open.")

# Finite supply in mass-equivalent units. Here and only for this example
# M1=M_i, the annulus is the only available stock, and all of it can be
# delivered. Use a fixed initial stock, without rescaling it as M grows.
stock_i = q_critical*m87
t0 = 1/(kappa*m87)
steady_time = stock_i/rate
exposure_limit = t0*q_critical/(1 + q_critical)
close([steady_time, exposure_limit], np.array([50.303045, 41.693118])*1e6*yr, 2e-8)
assert exposure_limit < steady_time < on_time


def exhaust(initial_mass, initial_stock, refill_fraction=0.):
    """Integrate critical delivery until the available stock is zero.

    Units are M_i for both state variables and t0 for the time. When
    specified, external replenishment is proportional to the CURRENT rate.
    """
    assert 0 <= refill_fraction < 1
    def evolve(tau, state):
        supply = state[0]**2
        return [supply, -(1-refill_fraction)*supply]

    def empty(tau, state):
        return state[1]

    empty.terminal = True
    empty.direction = -1
    history = solve_ivp(evolve, (0., 1.), [initial_mass, initial_stock], events=empty,
                        rtol=2e-12, atol=1e-15, method="DOP853")
    assert history.status == 1 and abs(history.y[1, -1]) < 2e-13
    close(history.y.sum(axis=0), initial_mass + initial_stock
          + refill_fraction*(history.y[0] - initial_mass))
    return history.y[0, -1], history.t[-1]*t0


full_mass, active_time = exhaust(1., q_critical)
close(full_mass, 1 + q_critical)
close(active_time, exposure_limit)
print(f"Only this annulus: initial stock {stock_i/solar:.9g} Msun, "
      f"max M_f/M_i={full_mass:.9g}, steady transit {steady_time/yr/1e6:.8g} Myr, "
      f"critical exposure {active_time/yr/1e6:.8g} Myr.")

# Count fixed initial stock equivalents and refills separately. The
# fifth parcel is partial. Waiting gaps contribute zero active time.
refill_to_double = m87 - stock_i
equivalents = refill_to_double/stock_i
assert 3 < equivalents < 4
accumulated, total_time = 1., 0.
for parcel in [q_critical]*4 + [1 - 4*q_critical]:
    assert 0 < parcel <= q_critical
    accumulated, elapsed = exhaust(accumulated, parcel)
    total_time += elapsed
close(accumulated, 2.)
close(total_time, on_time)
close(equivalents, 3.84244708, 1e-8)
close(refill_to_double/comparison*yr/solar, .373746627, 1e-8)
print(f"Additional initial-sized refills to double with zero ending stock: {equivalents:.9g}, "
      f"net refill {refill_to_double/solar:.9g} Msun, "
      f"mean {refill_to_double/comparison*yr/solar:.8g} Msun/yr.")

# Alternative history: the 350 km/s input now reaches the reservoir
# during active feeding. It is not also added directly to the hole.
eta_active = hl_coefficient/kappa
gain = q_critical/(1 - eta_active)
replenished_mass, replenished_time = exhaust(1., q_critical, eta_active)
close(replenished_mass, 1 + gain)
close(replenished_time, t0*gain/(1 + gain))
close(replenished_time/yr/1e6, 44.236762, 1e-8)
close(exhaust(1., q_critical, 1 - q_critical), [2., on_time])
assert active_time < replenished_time < on_time
print(f"Continuous trial refill while active: M_f/M_i={replenished_mass:.9g}, "
      f"exposure {replenished_time/yr/1e6:.8g} Myr.")

# If a stationary subsonic annulus is required again at the end and
# M1,f >= M_f, it must retain at least floor*M_f in the same approximation.
retained_limit = (1 + q_critical)/(1 + floor)
close(retained_limit - 1, q_critical - floor*retained_limit)
assert 1 < retained_limit < full_mass
print(f"With the endpoint floor: M_f/M_i <= {retained_limit:.9g} without refills, "
      f"net refill to double >= {1+2*floor-q_critical:.9g} M_i.")

# A different static family. Its formal integration to the point source
# is not an accretion solution and is not additional to the moving stock.
first_zero = pi/(2*k)
static_stock = static_fraction(first_zero, 0.)
close(static_stock, (pi/2 - 1)/beta)
close([first_zero/pc, static_stock], [337.747056, .567956544], 1e-8)
unity = brentq(lambda x: x/sin(x) - 1 - beta, pi/2, .9*pi)
close(static_fraction(unity/k, -cos(unity)/sin(unity)), 1.)
print(f"[PASS] Static C2=0: first zero {first_zero/pc:.7g} pc, M_sub/M_star={static_stock:.8g}. "
      f"Unit fraction in another static profile at {unity/k/pc:.7g} pc.")
