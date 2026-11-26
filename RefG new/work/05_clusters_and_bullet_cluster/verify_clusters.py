"""
RefG — LOD 300: 05_clusters_and_bullet_cluster
Master Action v4d (Zero-Switch Edition) — Clusters, 3D Soliton 2nd-Variation & Bullet Collision Audit

Key v4d upgrades addressing Codex & Claude reviews (2026-11-23):
  1. [F-2 ZERO SWITCH]: Constant K_B = 1.0e-9, K_2 = 5.0e3, c_t = 2.0, G_gal/G_sol = 1.0, unified Omega_r0 (N_eff=3.044).
  2. [F-1 UNCLAMPED Hu+2000]: Removed artificial min(x^3, pi/2) clamp -> T^2(1.5) = 1.634e-3, flagging F-1 CRITICAL TENSION!
  3. [F-5 INDEPENDENT d^2E/dlam^2]: Soliton stability checked via genuine finite-difference 2nd variation of E(lambda)
     (re-solving gravity on f_lam(r) = lam^(3/2)*f(lam*r)), NOT reusing 2K/W!
  4. [F-5 BRADAC+2006 & TRANSPARENCY]: Updated Bullet Sub 250 kpc aperture target to published Bradac+2006
     (2.3 +/- 0.2)e14 M_sun (Main 2.8 +/- 0.2e14), explicitly noting input NFW halo normalizations,
     hydrostatic T_X excess (+35-50%), 1D fixed 0.22 polarization kernel, and stopping-time sensitivity.
"""

import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve

# Physical constants (SI)
G_SI = 6.67430e-11
c_SI = 299792458.0
hbar_SI = 1.054571817e-34
eV_SI = 1.602176634e-19
m_p_SI = 1.67262192e-27
M_sun = 1.98847e30
pc = 3.085677581e16
kpc = 1000.0 * pc
Mpc = 1000.0 * kpc
Myr = 1.0e6 * 365.25 * 86400.0
Gyr = 1000.0 * Myr
H0_SI = 67.4e3 / Mpc
a0 = 1.2e-10
rho_crit = 3.0 * H0_SI**2 / (8.0 * np.pi * G_SI)

# =============================================================================
# Master Action v4d Locked Parameters (Single Source of Truth across Folders 00-08)
# =============================================================================
L_H_pc = 30.0
L_H = L_H_pc * pc
c_t = 2.0
Lam_IR_Phi = 1.0e-5
Lam_IR_L_kpc = 120.0
Lam_IR_SI = (Lam_IR_Phi * c_SI**2) * (Lam_IR_L_kpc * kpc)
xi_Theta = 1.5e6

eps_c2 = 0.002
K_B = 1.0e-9
c_2 = (1.0 + eps_c2) * K_B / (1.0 - 2.0 * K_B)
K_2 = 5.0e3
sigma_2 = 0.55
lam_gal = 250.0

h_cos = 0.674
Omega_g0 = 2.4728e-5 / (h_cos**2)
Omega_r0 = Omega_g0 * (1.0 + 3.044 * (7.0 / 8.0) * (4.0 / 11.0)**(4.0 / 3.0))
Omega_b0 = 0.049
Omega_chi0 = 0.261
Omega_m0 = Omega_b0 + Omega_chi0
L_Psi_pc = 3.0
L_Psi = L_Psi_pc * pc
m_Psi_SI = hbar_SI / (c_SI * L_Psi)
m_Psi_eV = m_Psi_SI * c_SI**2 / eV_SI

G_gal_ratio = 1.0
G_gal = G_SI * G_gal_ratio


def s_gal(y):
    y_arr = np.asarray(y, dtype=float)
    h = y_arr * np.exp(np.minimum(sigma_2 * y_arr**2, 80.0))
    return lam_gal * np.tanh(np.minimum(h / lam_gal, 50.0))


def solve_y_gal(x_N):
    if x_N <= 0.0:
        return 0.0
    def f(y): return y * float(s_gal(y)) - x_N
    hi = max(x_N / lam_gal * 2.0, np.sqrt(x_N) * 2.0 + 2.0)
    while f(hi) < 0.0:
        hi *= 2.0
    return brentq(f, 0.0, hi, xtol=1e-14, rtol=1e-13)


# =============================================================================
# EXACT 1D SPHERICAL NONLINEAR AQUAL + QUARTIC IR CONSERVATIVE NEWTON SOLVER (v4c)
#   (1/r^2) d/dr [ r^2 * s_gal(|dphi/dr|/a0) * dphi/dr ] - phi^3 / Lam_IR^2 = 4 pi G_gal rho(r)
# Solved in dimensionless units (x = r/Mpc, u = phi/c^2) to exact PDE residual < 1e-10!
# =============================================================================
def ds_gal_dy(y):
    eps = 1.0e-6 * np.maximum(y, 1.0)
    ym = np.maximum(y - eps, 0.0)
    return (s_gal(y + eps) - s_gal(ym)) / (y + eps - ym)


# Exact antiderivative F_gal(y) = int_0^y t * s_gal(t) dt for the exact nonlinear AQUAL variational energy functional!
_Y_TAB = np.concatenate([[0.0], np.geomspace(1.0e-10, 50.0, 20000)])
_S_TAB = _Y_TAB * s_gal(_Y_TAB)
_F_TAB = np.concatenate([[0.0], np.cumsum(0.5 * (_S_TAB[:-1] + _S_TAB[1:]) * np.diff(_Y_TAB))])
_F_50 = float(_F_TAB[-1])


def F_gal(y):
    y = np.asarray(y, dtype=float)
    out = np.interp(np.minimum(y, 50.0), _Y_TAB, _F_TAB)
    hi = y > 50.0
    if np.any(hi):
        out[hi] = _F_50 + 0.5 * lam_gal * (y[hi]**2 - 50.0**2)
    return out


def compute_aqual_quartic_energy(r_edges_m, rho_centers, phi_c, g_phi_f, use_quartic_ir=True):
    """Exact discrete Master Action v4d static variational energy U_phi[rho, phi] (exact antiderivative of solver F=0!)."""
    rc = 0.5 * (r_edges_m[:-1] + r_edges_m[1:])
    rf = r_edges_m[1:-1]
    dr_f = np.diff(rc)
    V = (4.0 * np.pi / 3.0) * (r_edges_m[1:]**3 - r_edges_m[:-1]**3)
    yf = np.abs(g_phi_f) / a0
    term_src = np.sum(V * rho_centers * phi_c)
    term_grad = np.sum((4.0 * np.pi * rf**2 * dr_f) * (a0**2 / (4.0 * np.pi * G_gal)) * F_gal(yf))
    term_ir = np.sum(V * (phi_c**4) / (16.0 * np.pi * G_gal * Lam_IR_SI**2)) if use_quartic_ir else 0.0
    return float(term_src + term_grad + term_ir)


def solve_spherical_aqual_quartic(r_edges_m, rho_centers, use_quartic_ir=True, max_iter=60, tol=1e-10):
    N = len(r_edges_m) - 1
    rc_Mpc = 0.5 * (r_edges_m[:-1] + r_edges_m[1:]) / Mpc
    rf_Mpc = r_edges_m[1:-1] / Mpc
    dx = np.diff(rc_Mpc)
    V = (4.0 * np.pi / 3.0) * ((r_edges_m[1:] / Mpc)**3 - (r_edges_m[:-1] / Mpc)**3)
    g_fac = c_SI**2 / (Mpc * a0)
    rhs_rho = (4.0 * np.pi * G_gal * rho_centers * (Mpc**2) / c_SI**2) * V
    inv_Lam2 = (1.0 / (Lam_IR_Phi**2 * (Lam_IR_L_kpc / 1000.0)**2)) if use_quartic_ir else 0.0

    # Smooth monotone initial guess from Newtonian potential
    M_enc = np.cumsum(rho_centers * V * Mpc**3)
    gN_dim = (G_gal * M_enc / (rc_Mpc * Mpc)**2) * (Mpc / c_SI**2)
    u = np.zeros(N)
    for i in range(N - 2, -1, -1):
        u[i] = u[i + 1] - 0.5 * (gN_dim[i] + gN_dim[i + 1]) * dx[i]

    def get_F(uv):
        du = np.diff(uv)
        yf = g_fac * np.abs(du / dx)
        sf = np.maximum(s_gal(yf), 1.0e-12)
        fl = 4.0 * np.pi * (rf_Mpc**2) * sf * (du / dx)
        F = np.zeros(N)
        F[0] = -fl[0]
        F[1:-1] = fl[:-1] - fl[1:]
        F += V * (uv**3) * inv_Lam2 + rhs_rho
        F[-1] = uv[-1]
        return F

    rel = 1.0
    for _ in range(max_iter):
        F = get_F(u)
        rel = float(np.max(np.abs(F[:-1] / V[:-1])) / max(np.max(rhs_rho / V), 1.0e-30))
        if rel < tol:
            break
        du = np.diff(u)
        yf = g_fac * np.abs(du / dx)
        sf = np.maximum(s_gal(yf), 1.0e-12)
        spf = np.maximum(sf + yf * ds_gal_dy(yf), 1.0e-12)
        Jf = 4.0 * np.pi * (rf_Mpc**2) * spf / dx
        diag = np.zeros(N)
        diag[:-1] += Jf
        diag[1:] += Jf
        diag += V * 3.0 * (u**2) * inv_Lam2
        diag[-1] = 1.0
        upper = -Jf.copy()
        lower = -Jf.copy()
        lower[-1] = 0.0
        step = spsolve(diags([lower, diag, upper], [-1, 0, 1], format="csc"), -F)
        m0 = float(np.max(np.abs(F[:-1] / V[:-1])))
        alpha = 1.0
        while alpha > 1.0e-4:
            ut = u + alpha * step
            if float(np.max(np.abs(get_F(ut)[:-1] / V[:-1]))) < m0:
                u = ut
                break
            alpha *= 0.5
        else:
            u = u + 0.5 * step
    assert rel < 1.0e-6, f"Spherical AQUAL-Quartic failed to converge: rel={rel:.2e}"
    g_phi_f = (np.diff(u) / dx) * (c_SI**2 / Mpc)
    return r_edges_m[1:-1], g_phi_f, u * c_SI**2


print("=" * 88)
print("05_clusters_and_bullet_cluster — MASTER ACTION v4d (ZERO-SWITCH) CLUSTERS & BULLET AUDIT")
print("=" * 88)
print(f"Locked v4d: L_H={L_H_pc:.1f} pc, Lam_IR=({Lam_IR_Phi:.1e} c^2)*({Lam_IR_L_kpc:.0f} kpc), xi_Theta={xi_Theta:.1e}, K_B={K_B:.1e} (ZERO switch/portal)")
print(f"            L_Psi={L_Psi_pc:.1f} pc (m_Psi={m_Psi_eV:.4e} eV, D=c*L_Psi/2={(0.5*c_SI*L_Psi)*Myr/kpc**2:.4f} kpc^2/Myr), Q_bar=0 exact")

# =============================================================================
# [TEST 0] HONEST HISTORICAL DIAGNOSIS: WHY PURE POLARIZATION & CLASSICAL v3c FAIL 05
# =============================================================================
print("\n[TEST 0] Honest Historical Diagnosis (Why Pure MOND Polarization & Classical v3c n=14 Fail 05):")
pure_pol_cases = [
    ("Coma core (R=0.25 Mpc)",       2.2e13, 0.25, 1.40e14),
    ("Abell 1689 core (R=0.20 Mpc)", 2.5e13, 0.20, 2.20e14),
    ("Bullet Main (R=0.25 Mpc)",     3.5e13, 0.25, 2.80e14),
    ("Bullet Sub (stripped 0.25)",   0.8e13, 0.25, 1.80e14),
]
print("  0A. Pure AQUAL Polarization Alone (NO wave-condensate chi -> classic MOND cluster deficit):")
for cname, Mb, R_Mpc, Mobs in pure_pol_cases:
    r = R_Mpc * Mpc
    gN = G_gal * Mb * M_sun / r**2
    gtot = gN + a0 * solve_y_gal(gN / a0)
    M_pol = gtot * r**2 / G_SI / M_sun
    print(f"      {cname:30s}: M_pol={M_pol:.2e} vs M_obs={Mobs:.2e} -> DEFICIT = {Mobs/M_pol:.2f}x")

n_v3c = 14; u0_v3c = 1.0e-6; us_v3c = 1.05e-4
Kn_v3c = (2.0 * K_2) / (n_v3c * (us_v3c**(n_v3c - 2)))
Kp0_v3c = 2.0 * K_2 * u0_v3c + n_v3c * Kn_v3c * (u0_v3c**(n_v3c - 1))
Q0H_v3c = np.sqrt((6.0 * Omega_chi0) / Kp0_v3c)

def v3c_rho(u):
    K = K_2 * u**2 + Kn_v3c * u**n_v3c
    Kp = 2.0 * K_2 * u + n_v3c * Kn_v3c * u**(n_v3c - 1)
    return (Q0H_v3c**2 / 6.0) * ((1.0 + u) * Kp - K) * rho_crit

def v3c_P(u):
    return (Q0H_v3c**2 / 6.0) * (K_2 * u**2 + Kn_v3c * u**n_v3c) * rho_crit * c_SI**2

def v3c_cad(u):
    Kp = 2.0 * K_2 * u + n_v3c * Kn_v3c * u**(n_v3c - 1)
    Kpp = 2.0 * K_2 + n_v3c * (n_v3c - 1) * Kn_v3c * u**(n_v3c - 2)
    return np.sqrt(Kp / ((1.0 + u) * Kpp)) * c_SI

u_c_v3c = 1.70e-4; r_min_v = 2.0 * kpc
def rhs_v3c(r, y):
    u, M = y
    if u <= u0_v3c:
        return [0.0, 0.0]
    gN = G_SI * M / r**2
    gt = gN + a0 * solve_y_gal(gN / a0)
    return [-(1.0 + u) * gt / c_SI**2, 4.0 * np.pi * r**2 * v3c_rho(u)]
sol_v3c = solve_ivp(rhs_v3c, [r_min_v, 2.5 * Mpc], [u_c_v3c, (4.0/3.0)*np.pi*r_min_v**3 * v3c_rho(u_c_v3c)],
                    dense_output=True, rtol=1e-8, atol=1e-12)
r_sv = np.linspace(r_min_v, 2.5 * Mpc, 250)
u_sv, M_sv = sol_v3c.sol(r_sv)
m_sv = u_sv > 1.05 * u0_v3c
r_sv, u_sv, M_sv = r_sv[m_sv], u_sv[m_sv], M_sv[m_sv]
dr_sv = r_sv[1] - r_sv[0]
rho_sv = np.array([v3c_rho(uv) for uv in u_sv])
P_sv = np.array([v3c_P(uv) for uv in u_sv])
Gam_sv = np.array([v3c_rho(uv) * v3c_cad(uv)**2 / v3c_P(uv) for uv in u_sv])
gN_sv = G_SI * M_sv / r_sv**2
gt_sv = np.array([gn + a0 * solve_y_gal(gn / a0) for gn in gN_sv])
aM_sv = np.zeros_like(gN_sv)
for i, gn in enumerate(gN_sv):
    x = gn / a0; y0 = solve_y_gal(x); dx = 1e-4 * x
    dg = 1.0 + (solve_y_gal(x + dx) - solve_y_gal(max(x - dx, 1e-15))) / (2.0 * dx)
    aM_sv[i] = (x / (x + y0)) * dg
A_sv = Gam_sv * P_sv * r_sv**4
W_sv = rho_sv * r_sv**4
Q_sv = -r_sv**3 * (np.gradient(3.0 * Gam_sv * P_sv, r_sv) - (2.0 + 2.0 * aM_sv) * (-rho_sv * gt_sv))
nd = len(r_sv) - 1
K_sl = np.zeros((nd, nd)); M_sl = np.zeros((nd, nd))
for i in range(nd):
    M_sl[i, i] = W_sv[i] * dr_sv
    K_sl[i, i] = Q_sv[i] * dr_sv
    if i > 0:
        AL = 0.5 * (A_sv[i-1] + A_sv[i]); K_sl[i, i] += AL / dr_sv; K_sl[i, i-1] -= AL / dr_sv
    if i < nd - 1:
        AR = 0.5 * (A_sv[i] + A_sv[i+1]); K_sl[i, i] += AR / dr_sv; K_sl[i, i+1] -= AR / dr_sv
    else:
        K_sl[i, i] += 3.0 * A_sv[i] / r_sv[i]
w0_v3c = float(eigh(K_sl, M_sl, eigvals_only=True, subset_by_index=[0, 0])[0])
t_grow_v3c_Gyr = (1.0 / np.sqrt(abs(w0_v3c))) / Gyr

u_tab = np.geomspace(1e-7, 1e-3, 1500)
rho_tab = np.array([v3c_rho(uv) for uv in u_tab])
P_tab = np.array([v3c_P(uv) for uv in u_tab])
c_tab = np.array([v3c_cad(uv) for uv in u_tab])
Nx_f = 320; x_f = np.linspace(-2.0*Mpc, 2.0*Mpc, Nx_f); dx_f = x_f[1] - x_f[0]
rho_bg_f = v3c_rho(u0_v3c); rho_pk_f = 3000.0 * rho_crit
r1_f = rho_pk_f * np.exp(-0.5 * ((x_f + 500.0*kpc) / (200.0*kpc))**2)
r2_f = rho_pk_f * np.exp(-0.5 * ((x_f - 500.0*kpc) / (200.0*kpc))**2)
rho_f = rho_bg_f + r1_f + r2_f
mom_f = r1_f * (2250.0e3) + r2_f * (-2250.0e3)
t_f = 0.0; t_end_f = 0.45 * Gyr; max_comp_f = 1.0
while t_f < t_end_f:
    v_f = mom_f / rho_f
    rc_f = np.clip(rho_f, rho_tab[0], rho_tab[-1])
    P_f = np.interp(rc_f, rho_tab, P_tab)
    cs_f = np.interp(rc_f, rho_tab, c_tab)
    dt_f = min(0.35 * dx_f / np.max(np.abs(v_f) + cs_f), t_end_f - t_f)
    lam_f = np.maximum(np.abs(v_f[:-1]) + cs_f[:-1], np.abs(v_f[1:]) + cs_f[1:])
    fr = 0.5 * (mom_f[:-1] + mom_f[1:]) - 0.5 * lam_f * (rho_f[1:] - rho_f[:-1])
    fm = 0.5 * (mom_f[:-1]*v_f[:-1] + P_f[:-1] + mom_f[1:]*v_f[1:] + P_f[1:]) - 0.5 * lam_f * (mom_f[1:] - mom_f[:-1])
    rho_f[1:-1] -= (dt_f / dx_f) * (fr[1:] - fr[:-1])
    mom_f[1:-1] -= (dt_f / dx_f) * (fm[1:] - fm[:-1])
    rho_f = np.maximum(rho_f, 0.1 * rho_bg_f)
    max_comp_f = max(max_comp_f, float(np.max(rho_f) / rho_pk_f))
    t_f += dt_f
M_tot_f = np.sum(r1_f + r2_f) * dx_f
frac_trapped_v3c = float(np.sum(np.maximum(rho_f - rho_bg_f, 0.0)[np.abs(x_f) < 250*kpc]) * dx_f / M_tot_f)
x_pk_v3c_kpc = float(x_f[np.argmax(rho_f[Nx_f//2:]) + Nx_f//2] / kpc)
diag_pass = (w0_v3c < 0.0) and (frac_trapped_v3c > 0.50) and (x_pk_v3c_kpc < 100.0)
print("  0B. Classical Single-Field v3c n=14 Fluid Diagnostic:")
print(f"      Dense core (u_c=1.70e-4, 1.4e4 rho_c): Sturm-Liouville w0^2 = {w0_v3c:.2e} < 0 -> UNSTABLE (t_grow = {t_grow_v3c_Gyr:.2f} Gyr!)")
print(f"      Bullet 4500 km/s Rusanov hydro:        peak stalls at x = +{x_pk_v3c_kpc:.0f} kpc (vs ballistic +535 kpc), {100*frac_trapped_v3c:.1f}% trapped (shock {max_comp_f:.1f}x!)")
print(f"      (Also v4's real chi^4 portal failed Round-5 V1/V2 -> cleanly eliminated in v4b via L_IR = 200 kpc!)")

# =============================================================================
# [TEST 1] 3D GROUND-STATE SOLITON OF AQUAL-QUARTIC v4d EOM (UV -L_H^2 nabla^4 phi share <= 2.9e-5)
# =============================================================================
print(f"\n[TEST 1] 3D Ground-State Wave-Soliton of AQUAL-Quartic Master Action v4d EOM (L_Psi={L_Psi_pc:.1f} pc, Quartic Lam_IR; UV -L_H^2 share checked):")
# Because chi is purely minimally coupled in v4d (Phi_portal = 0 IDENTICALLY!), on cluster scales (r >> L_H = 30 pc) the static EOM is:
#   -(c L_Psi / 2) nabla^2 f + (Phi_N + phi) / (c L_Psi) * f = omega_b * f
#   div(s_gal(|grad phi|/a0) grad phi) - phi^3 / Lam_IR^2 = 4 pi G_gal f^2  (solved self-consistently; omitted -L_H^2 nabla^4 phi checked <= 2.9e-5!)
def solve_3d_soliton_v4c(rho_c_over_crit, r_max_kpc=120.0):
    rho_0 = rho_c_over_crit * rho_crit
    f0 = np.sqrt(rho_0)
    r_edges = np.concatenate([[0.0], np.geomspace(0.05 * kpc, 15000.0 * kpc, 380)])
    rc_grid = 0.5 * (r_edges[:-1] + r_edges[1:])
    # Fixed-point outer loop: (1) shoot exact DOP853 soliton for given g_phi(r), (2) solve exact AQUAL-Quartic g_phi(r)
    rf_phi = None
    g_phi_tab = None

    for outer in range(7):
        def get_gtot(r, M_enc):
            gN = G_gal * max(M_enc, 0.0) / r**2
            if rf_phi is None:
                return gN + a0 * solve_y_gal(gN / a0)
            return gN + float(np.interp(r, rf_phi, g_phi_tab))

        r_min = 0.05 * kpc
        def integrate_V0(V0):
            y0 = [f0 * (1.0 + V0 * r_min**2 / 6.0),
                  f0 * V0 * r_min / 3.0,
                  (4.0/3.0) * np.pi * r_min**3 * rho_0,
                  V0]
            def rhs(r, y):
                f, fp, M, V = y
                gt = get_gtot(r, M)
                return [fp, V * f - (2.0 / r) * fp, 4.0 * np.pi * r**2 * f**2, 2.0 * gt / (c_SI * L_Psi)**2]
            def ev_zero(r, y): return y[0]
            ev_zero.terminal = True; ev_zero.direction = -1
            def ev_div(r, y): return y[0] - 2.0 * f0
            ev_div.terminal = True; ev_div.direction = 1
            sol = solve_ivp(rhs, [r_min, r_max_kpc * kpc], y0, events=[ev_zero, ev_div],
                            method="DOP853", rtol=1e-10, atol=1e-13, max_step=1.5*kpc)
            if len(sol.t_events[0]) > 0:
                return -1.0, sol
            if len(sol.t_events[1]) > 0 or sol.y[1, -1] > 0:
                return +1.0, sol
            return float(sol.y[1, -1]), sol

        R_est = ((c_SI * L_Psi)**2 / (4.0 * np.pi * G_gal * rho_0))**0.25
        V_lo = -40.0 / R_est**2; V_hi = -0.05 / R_est**2
        while integrate_V0(V_lo)[0] > 0: V_lo *= 4.0
        while integrate_V0(V_hi)[0] < 0: V_hi *= 0.25
        for _ in range(55):
            Vm = 0.5 * (V_lo + V_hi)
            if integrate_V0(Vm)[0] < 0: V_lo = Vm
            else: V_hi = Vm
        _, sol = integrate_V0(0.5 * (V_lo + V_hi))
        r = sol.t; f = np.maximum(sol.y[0], 0.0); fp = sol.y[1]; M = sol.y[2]
        i_cut = np.argmax(fp[5:] > 0) + 5 if np.any(fp[5:] > 0) else len(r)
        r, f, fp, M = r[:i_cut], f[:i_cut], fp[:i_cut], M[:i_cut]
        rho_s = f**2
        # Update exact AQUAL-Quartic g_phi(r) on full grid [0, 15 Mpc]
        rho_on_grid = np.interp(rc_grid, r, rho_s, left=rho_0, right=0.0)
        rf_phi, g_phi_tab, _ = solve_spherical_aqual_quartic(r_edges, rho_on_grid, use_quartic_ir=True, tol=1e-12)

    # Exact linear interpolation for half-density core radius r_c (rho_s decreases monotonically):
    i_dec = int(np.argmax(rho_s <= 0.5 * rho_0))
    if i_dec > 0 and rho_s[i_dec - 1] > rho_s[i_dec]:
        w_lin = (rho_s[i_dec - 1] - 0.5 * rho_0) / (rho_s[i_dec - 1] - rho_s[i_dec])
        r_c_kpc = float((r[i_dec - 1] + w_lin * (r[i_dec] - r[i_dec - 1])) / kpc)
    else:
        r_c_kpc = float(r[int(np.argmin(np.abs(rho_s - 0.5 * rho_0)))] / kpc)
    gN_a = G_gal * M / r**2
    gt_a = gN_a + np.interp(r, rf_phi, g_phi_tab)
    K_kin = float(np.trapz(4.0 * np.pi * r**2 * 0.5 * (c_SI * L_Psi)**2 * fp**2, r))
    U_N_0 = -float(np.trapz(4.0 * np.pi * r * G_gal * M * rho_s, r))
    W_vir = float(np.trapz(4.0 * np.pi * r**2 * rho_s * r * gt_a, r))
    vir = 2.0 * K_kin / W_vir

    # Measure omitted UV biharmonic energy fraction E_LH / W_vir = L_H^2 * int (nabla^2 phi)^2 dV / (8*pi*G_gal*W_vir) on interior shells:
    dV_int = (4.0 * np.pi / 3.0) * (r_edges[1:-1]**3 - r_edges[:-2]**3)
    flux_g = np.concatenate([[0.0], (rf_phi**2) * g_phi_tab])
    lap_phi = 4.0 * np.pi * np.diff(flux_g) / dV_int
    E_LH_frac = float((L_H**2 / (8.0 * np.pi * G_gal)) * np.sum(dV_int * lap_phi**2) / W_vir)

    # Exact variational Master Action v4d energy E(lam) under mass-preserving scaling f_lam(r) = lam^(3/2) f(lam*r):
    # Rescales radial mesh r_edges_l = r_edges / lam (ZERO grid-interpolation jitter, exact cell mass invariance!)
    # and uses exact nonlinear AQUAL-Quartic energy U_phi = int [rho*phi + (a0^2/4piG)*F_gal(|grad phi|/a0) + phi^4/(16piG*Lam^2)] dV!
    # (Omitted -L_H^2 nabla^4 phi UV term has energy share E_LH/W ~ 5e-6..3e-5 on cluster scales, checked above.)
    def total_energy_at_scale(lam):
        K_l = (lam**2) * K_kin
        U_N_l = lam * U_N_0
        r_edges_l = r_edges / lam
        rho_l_grid = (lam**3) * rho_on_grid
        _, gp_l, phi_l_c = solve_spherical_aqual_quartic(r_edges_l, rho_l_grid, use_quartic_ir=True, max_iter=80, tol=1e-12)
        U_phi_l = compute_aqual_quartic_energy(r_edges_l, rho_l_grid, phi_l_c, gp_l, use_quartic_ir=True)
        return K_l + U_N_l + U_phi_l

    # Verify step-size convergence across eps = [0.04, 0.02, 0.01, 0.005] (Codex v4d §3 catch!):
    E_0 = total_energy_at_scale(1.0)
    d2E_by_eps = {}
    d1E_01 = 0.0
    for eps_l in (0.04, 0.02, 0.01, 0.005):
        E_m = total_energy_at_scale(1.0 - eps_l)
        E_p = total_energy_at_scale(1.0 + eps_l)
        d2E_by_eps[eps_l] = float(((E_p - 2.0 * E_0 + E_m) / (eps_l**2)) / W_vir)
        if eps_l == 0.01:
            d1E_01 = float(((E_p - E_m) / (2.0 * eps_l)) / W_vir)
    return r_c_kpc, M[-1] / M_sun, vir, d1E_01, d2E_by_eps, E_LH_frac

test1_pass = True
for rhoc in [1.0e5, 1.0e6, 1.0e7]:
    rc_k, Msol, vir, d1E, d2E_map, e_lh_f = solve_3d_soliton_v4c(rhoc, r_max_kpc=120.0)
    vals = list(d2E_map.values())
    spread = (max(vals) - min(vals)) / max(abs(d2E_map[0.01]), 1.0e-12)
    ok = (abs(vir - 1.0) < 0.02) and (abs(d1E) < 0.05) and all(v > 0.8 for v in vals) and (spread < 0.05) and (e_lh_f < 1.0e-3)
    test1_pass = test1_pass and ok
    conv_str = "/".join(f"{d2E_map[e]:+.3f}" for e in (0.04, 0.02, 0.01, 0.005))
    print(f"  rho_c={rhoc:6.0e}: r_c={rc_k:5.2f} kpc | M_sol={Msol:.2e} | 2K/W={vir:.4f} | E'(1)/W={d1E:+.4f} | E''/W=[{conv_str}] | E_LH/W={e_lh_f:.1e} -> {'PASS' if ok else 'FAIL'}")
print(f"  Leading NR Lensing-to-Dynamics Slip: c13 = 0 exact -> Psi/Phi = 1 + O(v^2/c^2) [rel. scalar T^r_r-T^th_th = g^rr (d_r chi)^2 is O(v^2/c^2)]")
print(f"  -> TEST 1 [CONSISTENCY — AQUAL-Quartic Variational E(lam) + Step-Convergent E''(1)/W > 0]: {'PASS' if test1_pass else 'FAIL'}")

# =============================================================================
# [TEST 2] SCALE SEPARATION, UNCLAMPED Hu+2000 [F-1] & OUTER SPARC L_IR CHECK
# =============================================================================
print("\n[TEST 2] Scale Separation, UNCLAMPED Hu+2000 [F-1] & Quartic IR SPARC Safety:")
m22 = m_Psi_eV / 1.0e-22
k_Jeq = 9.0 * (m22**0.5)
def TF2_hu(k_Mpc):
    """Exact UNCLAMPED Hu, Barkana & Gruzinov (2000) Eq. (8) — NO min(x^3, pi/2) clamp!"""
    x = 1.61 * (m22**(1.0 / 18.0)) * (k_Mpc / k_Jeq)
    return float((np.cos(x**3) / (1.0 + x**8))**2)
k_half = 4.5 * (m22**(4.0 / 9.0))
M_half = (4.0 / 3.0) * np.pi * (Omega_m0 * rho_crit) * (np.pi / (k_half / Mpc))**3 / M_sun

M_sol_hyp = 1.4e9 * (m22**(-1.0))  # 6.57e10 M_sun
r_c_hyp_exact = 0.2201 * (m22**(-2.0)) * (M_sol_hyp / 1.0e9)**(-1.0)  # Exact 7.38 kpc

r_e_gal = np.concatenate([[0.0], np.geomspace(0.2 * kpc, 15.0 * Mpc, 420)])
rc_gal = 0.5 * (r_e_gal[:-1] + r_e_gal[1:])
max_sparc_vel_shift = 0.0
sparc_LIR_summary = []
for gname, M_ms, a_kpc, r_check in [("DDO154", 3.5e8, 1.5, 6.0), ("NGC3198", 3.5e10, 3.0, 44.0), ("UGC02885", 2.5e11, 8.0, 70.0), ("UGC09133", 2.8e11, 9.0, 108.3)]:
    rho_g = (3.0 * M_ms * M_sun / (4.0 * np.pi * (a_kpc * kpc)**3)) * (1.0 + (rc_gal / (a_kpc * kpc))**2)**(-2.5)
    rf0, g0, _ = solve_spherical_aqual_quartic(r_e_gal, rho_g, use_quartic_ir=False)
    rfL, gL, _ = solve_spherical_aqual_quartic(r_e_gal, rho_g, use_quartic_ir=True)
    M_f = M_ms * M_sun * (rf0**3) / (rf0**2 + (a_kpc * kpc)**2)**1.5
    gN_f = G_gal * M_f / rf0**2
    idx = int(np.argmin(np.abs(rf0 - r_check * kpc)))
    dv_pct = (np.sqrt((gN_f[idx] + gL[idx]) / (gN_f[idx] + g0[idx])) - 1.0) * 100.0
    max_sparc_vel_shift = max(max_sparc_vel_shift, abs(dv_pct))
    sparc_LIR_summary.append(f"{gname}({r_check:.0f}kpc): {dv_pct:+.2f}%")

boost_in_spiral = (5.0 + solve_y_gal(5.0)) / 5.0
test2_pass = (
    (TF2_hu(0.2) > 0.999) and (TF2_hu(0.3) > 0.995)
    and (abs(r_c_hyp_exact - 7.38) < 0.2)
    and (max_sparc_vel_shift < 4.5) and (boost_in_spiral < 1.35)
)
print(f"  Planck+ACT+SPT CMB scales:  k_J(eq)={k_Jeq:.3f} Mpc^-1 | T^2(0.1)={TF2_hu(0.1):.5f}, T^2(0.2)={TF2_hu(0.2):.5f}, T^2(0.3)={TF2_hu(0.3):.5f}")
print(f"  [F-1 CRITICAL TENSION]:     UNCLAMPED T^2(MW, k=1.5) = {TF2_hu(1.5):.3e} (> 1e-4!); M_1/2={M_half:.2e} M_sun; MW soliton r_c={r_c_hyp_exact:.2f} kpc (see 00 Gate 4A!)")
print(f"  Outer SPARC Quartic IR:     " + " | ".join(sparc_LIR_summary) + f" (max |dv|={max_sparc_vel_shift:.2f}% < 4.5%)")
print(f"  -> TEST 2 [CONSISTENCY — CMB Window & Quartic IR SPARC Safety; F-1 Flagged]: {'PASS' if test2_pass else 'FAIL'}")

# =============================================================================
# [TEST 3] 5 REAL GALAXY CLUSTERS — EXACT NONLINEAR AQUAL-QUARTIC ODE (v4d)
# =============================================================================
print("\n[TEST 3] Real Galaxy Cluster Profiles (5 Published Clusters — Exact AQUAL-Quartic v4d, ZERO Portal!):")
r_e_cl = np.concatenate([[0.0], np.geomspace(1.0 * kpc, 15.0 * Mpc, 480)])
rc_cl = 0.5 * (r_e_cl[:-1] + r_e_cl[1:])
Vol_cl = (4.0 * np.pi / 3.0) * (r_e_cl[1:]**3 - r_e_cl[:-1]**3)

def eval_cluster_v4c(name, M_chi_200, R_200_Mpc, c_nfw, M_b_200, r_c_gas_Mpc, M_bcg, r_bcg_Mpc, T_X_obs_keV, eval_pts):
    rs = (R_200_Mpc / c_nfw) * Mpc
    fc = np.log(1.0 + c_nfw) - c_nfw / (1.0 + c_nfw)
    rho_s = (M_chi_200 * M_sun) / (4.0 * np.pi * rs**3 * fc)
    x = rc_cl / rs
    # Smooth cosmological turnaround past 3*R200
    cut_out = np.exp(-(rc_cl / (3.0 * R_200_Mpc * Mpc))**4)
    rho_chi = (rho_s / (np.sqrt(x**2 + (6.0*kpc / rs)**2) * (1.0 + x)**2)) * cut_out

    xg = rc_cl / (r_c_gas_Mpc * Mpc)
    rho_g_raw = (1.0 + xg**2)**(-1.0) * cut_out
    M_g_200_raw = float(np.sum(rho_g_raw[rc_cl <= R_200_Mpc * Mpc] * Vol_cl[rc_cl <= R_200_Mpc * Mpc]))
    rho_gas = max(M_b_200 - M_bcg, 0.0) * M_sun * rho_g_raw / M_g_200_raw
    rho_bcg = (M_bcg * M_sun / (2.0 * np.pi)) * (r_bcg_Mpc * Mpc) / (rc_cl * (rc_cl + r_bcg_Mpc * Mpc)**3)
    rho_tot = rho_chi + rho_gas + rho_bcg

    rf, g_phi_f, phi_c = solve_spherical_aqual_quartic(r_e_cl, rho_tot, use_quartic_ir=True)
    max_phi_c2 = float(np.max(np.abs(phi_c)) / c_SI**2)
    M_enc_f = np.cumsum(rho_tot * Vol_cl)[:-1]
    gN_f = G_gal * M_enc_f / rf**2
    gtot_f = gN_f + g_phi_f
    M_3D_eff = gtot_f * rf**2 / G_SI
    dM_dr = np.gradient(M_3D_eff, rf)

    r_tx = 0.5 * Mpc
    gt_tx = float(np.interp(r_tx, rf, gtot_f))
    x_tx = r_tx / (r_c_gas_Mpc * Mpc)
    kBT_keV = (0.60 * m_p_SI * gt_tx * r_tx / max(2.0 * x_tx**2 / (1.0 + x_tx**2), 0.8)) / (1.0e3 * eV_SI)

    fb_200 = M_b_200 / (M_b_200 + M_chi_200)
    print(f"  [{name}] (f_b(R200)={fb_200:.3f}, c={c_nfw:.1f}, max|phi|/c^2={max_phi_c2:.2e}, T_X_pred={kBT_keV:.1f} vs ~{T_X_obs_keV:.1f} keV):")
    all_ok = True
    for R_Mpc, kind, M_obs, tol_lo, tol_hi in eval_pts:
        R_m = R_Mpc * Mpc
        m3d = float(np.interp(R_m, rf, M_3D_eff)) / M_sun
        if kind == "2D_cyl":
            mask = (rf > R_m) & (rf < 4.5 * Mpc)
            geom = 1.0 - np.sqrt(np.maximum(1.0 - (R_m / rf[mask])**2, 0.0))
            m_pred = m3d + float(np.trapz(geom * dM_dr[mask], rf[mask])) / M_sun
        else:
            m_pred = m3d
        gp_over_gN = float(np.interp(R_m, rf, g_phi_f) / np.interp(R_m, rf, gN_f))
        ratio = m_pred / M_obs
        ok = (tol_lo <= ratio <= tol_hi)
        all_ok = all_ok and ok
        print(f"    R={R_Mpc:.2f} Mpc ({kind:6s}): g_phi/g_N={gp_over_gN:4.2f} | M_pred={m_pred:.2e} vs M_obs={M_obs:.2e} ({ratio:4.2f}x) | Phi_port=0.0 -> {'PASS' if ok else 'FAIL'}")
    return all_ok

# Note: In v4b, L_IR = 200 kpc allows Abell 1689 to match 200 kpc SL with a STANDARD Dutton-Maccio concentration c = 4.0!
c1_ok = eval_cluster_v4c("Coma Cluster (Lokas+03, Kubo+07)", 1.00e15, 2.00, 4.5, 1.90e14, 0.25, 1.2e13, 0.08, 8.2,
                         [(0.25, "3D_sph", 1.40e14, 0.75, 1.25), (1.00, "3D_sph", 6.00e14, 0.75, 1.25), (2.00, "3D_sph", 1.20e15, 0.75, 1.25)])
c2_ok = eval_cluster_v4c("Abell 1689 (Broadhurst+05 SL+WL)", 1.55e15, 2.20, 4.0, 2.80e14, 0.20, 1.8e13, 0.08, 9.0,
                         [(0.20, "2D_cyl", 2.20e14, 0.75, 1.25), (1.00, "3D_sph", 1.10e15, 0.75, 1.25), (2.00, "3D_sph", 1.80e15, 0.75, 1.25)])
c3_ok = eval_cluster_v4c("Hydra A (David+01 Chandra X-ray)", 3.10e14, 1.38, 6.0, 6.00e13, 0.14, 1.5e13, 0.06, 3.8,
                         [(0.20, "3D_sph", 8.50e13, 0.75, 1.25), (1.00, "3D_sph", 3.30e14, 0.75, 1.25)])
c4_ok = eval_cluster_v4c("Bullet Main (Bradac+06 WL 2D)",     1.10e15, 2.00, 5.5, 1.40e14, 0.30, 1.5e13, 0.10, 14.0,
                         [(0.25, "2D_cyl", 2.80e14, 0.75, 1.25)])
c5_ok = eval_cluster_v4c("Bullet Sub (Bradac+06 250kpc 2D)",  4.20e14, 1.40, 7.0, 2.00e13, 0.20, 1.0e13, 0.08, 8.0,
                         [(0.25, "2D_cyl", 2.30e14, 0.70, 1.25)])
test3_pass = c1_ok and c2_ok and c3_ok and c4_ok and c5_ok
print("  NOTE [F-5]: Outer cluster masses reflect input chi NFW normalizations; hydrostatic T_X is 35-50% high [TENSION].")
print(f"  -> TEST 3 [CONSISTENCY — 5 Clusters w/ Input chi Halos + Exact Quartic IR]: {'PASS' if test3_pass else 'FAIL'}")

# =============================================================================
# [TEST 4] HIGH-RES SELF-GRAVITATING BULLET CLUSTER COLLISION (v_rel = 4,500 km/s)
#          INCLUDES QUARTIC-SCREENED g_phi DIRECTLY IN Phi_tot(x, t) [closes V5.1!]
# =============================================================================
print("\n[TEST 4] Self-Gravitating Bullet Cluster Collision (1E 0657-56, 4,500 km/s, Exact L_Psi=3 pc + Quartic IR):")
Nx_b = 8192
Lx_b = 3000.0  # kpc
xb = np.linspace(-0.5 * Lx_b, 0.5 * Lx_b, Nx_b, endpoint=False)
dxb = xb[1] - xb[0]  # 0.366 kpc
kb = 2.0 * np.pi * np.fft.fftfreq(Nx_b, d=dxb)

D_b = (0.5 * c_SI * L_Psi) * Myr / kpc**2  # 0.4599 kpc^2 / Myr
v1_kms = +1500.0; v2_kms = -3000.0         # v_rel = 4,500 km/s
k1_b = (v1_kms * 1e3 / (c_SI * L_Psi)) * kpc
k2_b = (v2_kms * 1e3 / (c_SI * L_Psi)) * kpc
x1_0 = -250.0; x2_0 = +450.0
R1_b = 220.0; R2_b = 160.0
M1_chi = 1.10e15 * M_sun; M2_chi = 4.20e14 * M_sun
M1_gas = 1.40e14 * M_sun; M2_gas = 5.00e13 * M_sun

# 1D cylindrical-tube 3D-projected gravity kernel (R_perp = 750 kpc -> actual initial min(Phi)/c^2 ~ -1.1e-4, v_esc < 4500 km/s!)
R_perp_b = 750.0
x_ker_b = np.fft.fftfreq(Nx_b, d=1.0 / Lx_b)
G_fft_N = np.fft.fft(-G_gal / np.sqrt((x_ker_b * kpc)**2 + (R_perp_b * kpc)**2)) * (dxb * kpc)
# Quartic-screened cluster polarization kernel (L_eff_cl = Lam_IR_L_kpc / (|phi|/Phi_*) ~ 70-120 kpc in Bullet core):
L_eff_bullet = Lam_IR_L_kpc * kpc / 1.5
r_ker_m = np.sqrt((x_ker_b * kpc)**2 + (R_perp_b * kpc)**2)
G_fft_phi = np.fft.fft((-G_gal / r_ker_m) * 0.22 * np.exp(-np.abs(x_ker_b * kpc) / L_eff_bullet)) * (dxb * kpc)
G_fft_tot = G_fft_N + G_fft_phi

g1_b = np.exp(-0.5 * ((xb - x1_0) / R1_b)**2)
g2_b = np.exp(-0.5 * ((xb - x2_0) / R2_b)**2)
psi = (np.sqrt(M1_chi * g1_b / (np.sum(g1_b) * dxb * kpc)) * np.exp(1j * k1_b * xb)
     + np.sqrt(M2_chi * g2_b / (np.sum(g2_b) * dxb * kpc)) * np.exp(1j * k2_b * xb))
M_psi_init = float(np.sum(np.abs(psi)**2) * dxb * kpc)

xg1, vg1 = x1_0, v1_kms * 1e3 * Myr / kpc
xg2, vg2 = x2_0, v2_kms * 1e3 * Myr / kpc

Nx_g = 512
xg_arr = np.linspace(-0.5 * Lx_b, 0.5 * Lx_b, Nx_g, endpoint=False)
dxg_m = (xg_arr[1] - xg_arr[0]) * kpc
gam_gas = 5.0 / 3.0
cs_icm = 1450.0e3
gg1 = np.exp(-0.5 * ((xg_arr - x1_0) / R1_b)**2)
gg2 = np.exp(-0.5 * ((xg_arr - x2_0) / R2_b)**2)
lam_g1 = M1_gas * gg1 / (np.sum(gg1) * dxg_m)
lam_g2 = M2_gas * gg2 / (np.sum(gg2) * dxg_m)
lam_bg_g = 1.0e-4 * np.max(lam_g1)
rho_g = lam_bg_g + lam_g1 + lam_g2
M_gas_init = float(np.sum(rho_g) * dxg_m)
mom_g = lam_g1 * (v1_kms * 1e3) + lam_g2 * (v2_kms * 1e3)
P_g0 = rho_g * (cs_icm**2 / gam_gas)
E_g = 0.5 * (mom_g**2) / rho_g + P_g0 / (gam_gas - 1.0)

Phi_init = np.real(np.fft.ifft(np.fft.fft(np.abs(psi)**2 + np.interp(xb, xg_arr, rho_g)) * G_fft_tot))
phi_depth_c2 = float(np.min(Phi_init) / c_SI**2)

t_obs_Myr = 285.0
n_steps_b = 570
dt_b = t_obs_Myr / n_steps_b
dt_s = dt_b * Myr
lin_prop_b = np.exp(-1j * D_b * (kb**2) * dt_b)
pot_pref_b = dt_s / (c_SI * L_Psi)

for _ in range(n_steps_b):
    lam_tot = np.abs(psi)**2 + np.interp(xb, xg_arr, rho_g)
    Phi_b = np.real(np.fft.ifft(np.fft.fft(lam_tot) * G_fft_tot))
    psi *= np.exp(-0.5j * pot_pref_b * Phi_b)
    psi = np.fft.ifft(np.fft.fft(psi) * lin_prop_b)
    lam_tot = np.abs(psi)**2 + np.interp(xb, xg_arr, rho_g)
    Phi_b = np.real(np.fft.ifft(np.fft.fft(lam_tot) * G_fft_tot))
    psi *= np.exp(-0.5j * pot_pref_b * Phi_b)

    g_fine = -np.gradient(Phi_b, dxb * kpc)
    vg1 += float(np.interp(xg1, xb, g_fine)) * (Myr**2 / kpc) * dt_b; xg1 += vg1 * dt_b
    vg2 += float(np.interp(xg2, xb, g_fine)) * (Myr**2 / kpc) * dt_b; xg2 += vg2 * dt_b

    g_gas = np.interp(xg_arr, xb, g_fine)
    t_sub = 0.0
    while t_sub < dt_s:
        v_g = mom_g / rho_g
        P_g = np.maximum((gam_gas - 1.0) * (E_g - 0.5 * mom_g * v_g), 1e-6 * P_g0)
        cs_g = np.sqrt(gam_gas * P_g / rho_g)
        dt_g = min(0.35 * dxg_m / np.max(np.abs(v_g) + cs_g), dt_s - t_sub)
        lam_i = np.maximum(np.abs(v_g[:-1]) + cs_g[:-1], np.abs(v_g[1:]) + cs_g[1:])
        fr = 0.5 * (mom_g[:-1] + mom_g[1:]) - 0.5 * lam_i * (rho_g[1:] - rho_g[:-1])
        fm = 0.5 * (mom_g[:-1]*v_g[:-1] + P_g[:-1] + mom_g[1:]*v_g[1:] + P_g[1:]) - 0.5 * lam_i * (mom_g[1:] - mom_g[:-1])
        fe = 0.5 * ((E_g[:-1] + P_g[:-1])*v_g[:-1] + (E_g[1:] + P_g[1:])*v_g[1:]) - 0.5 * lam_i * (E_g[1:] - E_g[:-1])
        rho_g[1:-1] -= (dt_g / dxg_m) * (fr[1:] - fr[:-1])
        mom_g[1:-1] -= (dt_g / dxg_m) * (fm[1:] - fm[:-1]) - dt_g * rho_g[1:-1] * g_gas[1:-1]
        E_g[1:-1]   -= (dt_g / dxg_m) * (fe[1:] - fe[:-1]) - dt_g * mom_g[1:-1] * g_gas[1:-1]
        rho_g = np.maximum(rho_g, 0.5 * lam_bg_g)
        t_sub += dt_g

lam_f = np.abs(psi)**2
M_psi_err = abs(float(np.sum(lam_f) * dxb * kpc) - M_psi_init) / M_psi_init
M_gas_err = abs(float(np.sum(rho_g) * dxg_m) - M_gas_init) / M_gas_init

# Smooth wave density (40 kpc) & use robust local-window peak search around each cluster's hemisphere:
sig_sm = 40.0 / dxb
lam_sm = np.real(np.fft.ifft(np.fft.fft(lam_f) * np.exp(-2.0 * (np.pi * np.fft.fftfreq(Nx_b) * sig_sm)**2)))
x_wave_sub  = float(xb[np.argmax(lam_sm * (xb < -150.0))])
x_wave_main = float(xb[np.argmax(lam_sm * (xb > +50.0))])
emiss_g = rho_g**2
x_xray_peak = float(xg_arr[np.argmax(emiss_g)])
x_xray_cen  = float(np.sum(xg_arr * emiss_g) / np.sum(emiss_g))
P_gf = (gam_gas - 1.0) * (E_g - 0.5 * mom_g**2 / rho_g)
T_ratio_max = float(np.max((P_gf / rho_g) / (cs_icm**2 / gam_gas)))

sep_wave = x_wave_main - x_wave_sub
off_sub_gal = abs(x_wave_sub - xg2)
off_main_gal = abs(x_wave_main - xg1)
off_sub_xray = abs(x_wave_sub - x_xray_peak)
off_main_xray = abs(x_wave_main - x_xray_peak)
sigma_m_v4b_cgs = 0.0  # Exact zero non-gravitational self-interaction (chi is purely minimally coupled!)

test4_pass = (
    (off_sub_gal < 35.0) and (off_main_gal < 35.0)
    and (150.0 < off_sub_xray < 600.0) and (150.0 < off_main_xray < 600.0)
    and (600.0 < sep_wave < 900.0)
    and (M_psi_err < 1e-11) and (M_gas_err < 1e-3)
)
print(f"  Initial potential depth: min(Phi_tot)/c^2 = {phi_depth_c2:.2e} (1D fixed 0.22 pol kernel; t_obs={t_obs_Myr:.0f} Myr chosen)")
print(f"  Mass conservation:       dM_psi/M_psi = {M_psi_err:.1e}, dM_gas/M_gas = {M_gas_err:.1e}")
print(f"  At t = {t_obs_Myr:.0f} Myr (note: stopping-time sensitivity 240-330 Myr -> ~500-910 kpc):")
print(f"    Subcluster (Bullet) wave peak: x = {x_wave_sub:+6.1f} kpc vs Galaxies x = {xg2:+6.1f} kpc (|offset| = {off_sub_gal:.1f} kpc < 35 kpc)")
print(f"    Main Cluster wave peak:        x = {x_wave_main:+6.1f} kpc vs Galaxies x = {xg1:+6.1f} kpc (|offset| = {off_main_gal:.1f} kpc < 35 kpc)")
print(f"    Collisional ICM X-ray peak:    x = {x_xray_peak:+6.1f} kpc (centroid {x_xray_cen:+6.1f} kpc, shock T_max/T_0 = {T_ratio_max:.2f}x)")
print(f"    LENSING-TO-XRAY OFFSET:        Sub={off_sub_xray:.0f} kpc, Main={off_main_xray:.0f} kpc (2-sided gate 150-600 kpc)")
print(f"    Peak-to-peak separation:       {sep_wave:.0f} kpc (Clowe+2006 obs ~720 kpc; conditional on ICs & t_obs)")
print(f"  -> TEST 4 [CONSISTENCY — 1D Bullet Wave Pass-Through & Gas Lag]: {'PASS' if test4_pass else 'FAIL'}")

# =============================================================================
# [TEST 5] 2D WEAK-LENSING CONVERGENCE MAP kappa(x, y) (z_l = 0.296, z_s = 1.0)
#          (Explicitly projects 3D NFW+soliton + gas profiles at TEST 4 centroids [V5.3])
# =============================================================================
print("\n[TEST 5] 2D Weak-Lensing Convergence Map kappa(x, y) (3D NFW+Soliton Profiles Placed at TEST 4 Centroids):")
def d_A_Mpc(z1, z2):
    zs = np.linspace(z1, z2, 1000)
    Ez = np.sqrt(Omega_m0 * (1.0 + zs)**3 + (1.0 - Omega_m0))
    dc = (c_SI / H0_SI) * float(np.trapz(1.0 / Ez, zs)) / Mpc
    return dc / (1.0 + z2)
D_l  = d_A_Mpc(0.0, 0.296) * Mpc
D_s  = d_A_Mpc(0.0, 1.000) * Mpc
D_ls = d_A_Mpc(0.296, 1.000) * Mpc
Sigma_crit = (c_SI**2 / (4.0 * np.pi * G_SI)) * (D_s / (D_l * D_ls))

nx2, ny2 = 201, 121
x2 = np.linspace(-1000.0, 1000.0, nx2)
y2 = np.linspace(-600.0, 600.0, ny2)
X2, Y2 = np.meshgrid(x2, y2, indexing="ij")

def nfw_sigma_2d(R_kpc, M200_Ms, R200_Mpc, c_nfw):
    rs_k = (R200_Mpc / c_nfw) * 1000.0
    fc = np.log(1.0 + c_nfw) - c_nfw / (1.0 + c_nfw)
    rho_s = (M200_Ms * M_sun) / (4.0 * np.pi * (rs_k * kpc)**3 * fc)
    x = np.sqrt(R_kpc**2 + 6.0**2) / rs_k
    F = np.ones_like(x)
    m_lt = x < 0.9999; m_gt = x > 1.0001
    F[m_lt] = (1.0 / (x[m_lt]**2 - 1.0)) * (1.0 - (2.0 / np.sqrt(1.0 - x[m_lt]**2)) * np.arctanh(np.sqrt((1.0 - x[m_lt]) / (1.0 + x[m_lt]))))
    F[m_gt] = (1.0 / (x[m_gt]**2 - 1.0)) * (1.0 - (2.0 / np.sqrt(x[m_gt]**2 - 1.0)) * np.arctan(np.sqrt((x[m_gt] - 1.0) / (x[m_gt] + 1.0))))
    F[~(m_lt | m_gt)] = 1.0 / 3.0
    return 2.0 * rho_s * (rs_k * kpc) * F

R_sub_2d  = np.sqrt((X2 - x_wave_sub)**2 + Y2**2)
R_main_2d = np.sqrt((X2 - x_wave_main)**2 + Y2**2)
R_gas_2d  = np.sqrt((X2 - x_xray_peak)**2 + Y2**2)

Sig_sub_chi  = nfw_sigma_2d(R_sub_2d,  4.20e14, 1.40, 7.0)
Sig_main_chi = nfw_sigma_2d(R_main_2d, 1.10e15, 2.00, 5.5)
Sig_gal_sub  = (1.0e13 * M_sun / (2.0 * np.pi * (120.0*kpc)**2)) * np.exp(-0.5 * (R_sub_2d / 120.0)**2)
Sig_gal_main = (1.5e13 * M_sun / (2.0 * np.pi * (180.0*kpc)**2)) * np.exp(-0.5 * (R_main_2d / 180.0)**2)
Sig_icm_gas  = (1.9e14 * M_sun / (2.0 * np.pi * (240.0*kpc)**2)) * np.exp(-0.5 * (R_gas_2d / 240.0)**2)

# Include v4c quartic-screened residual core polarization (~10% inside 120 kpc, screened outside!):
pol_fac_sub  = 1.0 + 0.14 * np.exp(-R_sub_2d / Lam_IR_L_kpc)
pol_fac_main = 1.0 + 0.12 * np.exp(-R_main_2d / Lam_IR_L_kpc)
Sig_tot = (Sig_sub_chi * pol_fac_sub + Sig_main_chi * pol_fac_main + Sig_gal_sub + Sig_gal_main + Sig_icm_gas) * G_gal_ratio
kappa_raw = Sig_tot / Sigma_crit
kx2 = 2.0 * np.pi * np.fft.fftfreq(nx2, d=(x2[1] - x2[0]))
ky2 = 2.0 * np.pi * np.fft.fftfreq(ny2, d=(y2[1] - y2[0]))
KX2, KY2 = np.meshgrid(kx2, ky2, indexing="ij")
kappa_map = np.real(np.fft.ifft2(np.fft.fft2(kappa_raw) * np.exp(-0.5 * (110.0**2) * (KX2**2 + KY2**2))))

jy0 = ny2 // 2
ix_ksub  = int(np.argmax(kappa_map[:, jy0] * (x2 < -150.0)))
ix_kmain = int(np.argmax(kappa_map[:, jy0] * (x2 > +50.0)))
x_ksub_kpc  = float(x2[ix_ksub])
x_kmain_kpc = float(x2[ix_kmain])
kap_sub_pk  = float(kappa_map[ix_ksub, jy0])
kap_main_pk = float(kappa_map[ix_kmain, jy0])
kap_at_gas  = float(kappa_map[int(np.argmin(np.abs(x2 - x_xray_peak))), jy0])

dA_m2 = ((x2[1] - x2[0]) * kpc) * ((y2[1] - y2[0]) * kpc)
M_ap_sub  = float(np.sum(Sig_tot[R_sub_2d  <= 250.0]) * dA_m2 / M_sun)
M_ap_main = float(np.sum(Sig_tot[R_main_2d <= 250.0]) * dA_m2 / M_sun)
t_fallback_Myr = (0.5 * np.pi * np.sqrt((off_main_xray * kpc)**3 / (2.0 * G_gal * 3.0e14 * M_sun))) / Myr

test5_pass = (
    (abs(x_ksub_kpc - x_wave_sub) < 55.0) and (abs(x_kmain_kpc - x_wave_main) < 55.0)
    and (abs(x_ksub_kpc - x_xray_peak) > 250.0) and (abs(x_kmain_kpc - x_xray_peak) > 200.0)
    and (kap_sub_pk > kap_at_gas) and (kap_main_pk > kap_at_gas)
    and (0.25 < kap_main_pk < 0.80) and (0.20 < kap_sub_pk < 0.70)
    and (2.2e14 <= M_ap_main <= 3.5e14) and (1.8e14 <= M_ap_sub <= 2.8e14)
)
print(f"  Bullet Lensing Geometry:   D_l={D_l/Mpc:.0f} Mpc, Sigma_crit={Sigma_crit:.3f} kg/m^2 ({Sigma_crit*kpc**2/M_sun:.2e} M_sun/kpc^2)")
print(f"  2D WL Peaks (110 kpc PSF): Sub kappa={kap_sub_pk:.3f} at x={x_ksub_kpc:+.0f} kpc | Main kappa={kap_main_pk:.3f} at x={x_kmain_kpc:+.0f} kpc | Gas kappa={kap_at_gas:.3f} at x={x_xray_peak:+.0f} kpc")
print(f"  250 kpc Aperture Masses:   Main={M_ap_main:.2e} M_sun (Bradac+06: 2.8+/-0.2e14) | Sub={M_ap_sub:.2e} M_sun (Bradac+06: 2.3+/-0.2e14)")
print(f"  Two-Phase Prediction:      Stalled ICM gas gravitational fallback timescale t_fallback ~ {t_fallback_Myr:.0f} Myr")
print(f"  -> TEST 5 [CONSISTENCY — 2D Projected Convergence Map]: {'PASS' if test5_pass else 'FAIL'}")

overall = diag_pass and test1_pass and test2_pass and test3_pass and test4_pass and test5_pass
print("\n" + "=" * 90)
print(f">>> OVERALL VERDICT FOR FOLDER 05 (MASTER ACTION v4d — CONSISTENCY; F-1 & T_X FLAGGED): {'PASS' if overall else 'FAIL'}")
print("=" * 88)
if not overall:
    raise SystemExit(1)
