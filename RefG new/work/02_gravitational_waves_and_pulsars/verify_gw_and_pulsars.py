"""
RefG — LOD 300: 02_gravitational_waves_and_pulsars
Master Action v4d (Zero-Switch Edition) — 7-DOF GW Spectrum & Binary Pulsar Consistency Audit

Key v4d upgrades addressing Codex & Claude reviews (2026-11-23):
  1. [F-2 ZERO SWITCH]: Constant K_B = 1.0e-9, c_2 = (1+eps_c2)*K_B/(1-2*K_B), K_2 = 5.0e3, c_t = 2.0.
     -> Cuts binary pulsar dipole radiation by ~200x (J1738+0333 dipole = 8.82e-5 vs +2% in v4c!).
  2. [F-7]: Fixed PSR J1738+0333 1-sigma uncertainty from 0.065 to published 0.125 (Freire+2012).
  3. Exact Schur-complement 2x2 spin-0 speeds at radiation scale (c_(s,-) = 1.000000 c, c_(s,+) = 93.12 c).
  4. Transparently notes weak-field sensitivity scaling (1.0/1.6/2.0x; see G-6) and flags F-1 bound-halo PTA tension.
"""

import numpy as np

G_SI = 6.67430e-11
c_SI = 299792458.0
M_sun = 1.98847e30
pc = 3.085677581491367e16
kpc = 1000.0 * pc
Mpc = 1.0e6 * pc
H0_SI = 67.4e3 / Mpc
rho_crit = 3.0 * H0_SI**2 / (8.0 * np.pi * G_SI)

# =============================================================================
# Master Action v4d Locked Parameters (Identical to Folders 00, 01 & 06)
# =============================================================================
L_H_pc = 30.0
L_H = L_H_pc * pc
c_t = 2.0
Lam_IR_Phi = 1.0e-5
Lam_IR_L_kpc = 120.0
xi_Theta = 1.5e6

eps_c2 = 0.002
K_B = 1.0e-9
c_2 = (1.0 + eps_c2) * K_B / (1.0 - 2.0 * K_B)
K_2 = 5.0e3
sigma_2 = 0.55
lam_gal = 250.0
a0 = 1.2e-10
L_Psi_pc = 3.0
L_Psi = L_Psi_pc * pc
Omega_chi0 = 0.261


def schur_spin0_speeds(KB_val, c2_val, s_eff, K2_eff):
    K_red = np.array([[2.0 * (2.0 + 3.0 * c2_val) / c2_val, 0.0], [0.0, K2_eff]])
    G_red = np.array([
        [2.0 * (2.0 - KB_val) / KB_val, -2.0 * (2.0 - KB_val) / KB_val],
        [-2.0 * (2.0 - KB_val) / KB_val, (2.0 - KB_val)**2 / KB_val + (2.0 - KB_val) * (1.0 + s_eff)],
    ])
    Ki = np.diag(1.0 / np.sqrt(np.diag(K_red)))
    X = np.sort(np.linalg.eigvalsh(Ki @ G_red @ Ki))
    return float(np.sqrt(max(X[1], 0.0))), float(np.sqrt(max(X[0], 0.0)))


def peters_mathews_f(e):
    return (1.0 + (73.0 / 24.0) * e**2 + (37.0 / 96.0) * e**4) / ((1.0 - e**2)**3.5)


def peters_mathews_dipole_f(e):
    return (1.0 + 0.5 * e**2) / ((1.0 - e**2)**2.5)


def pdot_gr(m1_msun, m2_msun, Pb_sec, e):
    m1 = m1_msun * M_sun
    m2 = m2_msun * M_sun
    M = m1 + m2
    mu = (m1 * m2) / M
    x_orb = (2.0 * np.pi * G_SI * M / (Pb_sec * c_SI**3))**(1.0 / 3.0)
    return -(192.0 * np.pi / 5.0) * (mu / M) * (x_orb**5) * peters_mathews_f(e)


print("=" * 90)
print("02_gravitational_waves_and_pulsars — MASTER ACTION v4d (ZERO-SWITCH) GW & PULSAR AUDIT")
print("=" * 90)

kL_NS_sq = (L_H / 12.0e3)**2
K2_eff_NS = K_2 + c_t * kL_NS_sq
delta_alpha_2_NS = 2.0 * K2_eff_NS / ((2.0 - K_B) * (1.0 + kL_NS_sq)**2)
r_s_NS = 2.0 * G_SI * (1.4 * M_sun) / c_SI**2
alpha_NS_chi = r_s_NS / (2.0 * L_Psi)
dt_PTA_bg_ns = (np.pi * G_SI * (Omega_chi0 * rho_crit) * (L_Psi / c_SI)**2 / (2.0 * c_SI / L_Psi)) * 1.0e9
ns_shield_pass = (delta_alpha_2_NS < 1.0e-20) and (alpha_NS_chi < 1.0e-10)

c1 = K_B
c3 = -K_B
c13 = c1 + c3  # exact 0 from Maxwell F^2 coupling
c4_NS = (2.0 - K_B) / (1.0 + kL_NS_sq)
c14 = c1 + c4_NS

alpha_1 = -4.0 * c14
c2_mw = c_2 + (2.0 - K_B) * xi_Theta * (1.70e-6)**2
alpha_2_ea_mw = 0.5 * alpha_1 + (c14 * (c14 + 3.0 * c2_mw)) / (c2_mw * (2.0 - c14))
alpha_2_exact = alpha_2_ea_mw + delta_alpha_2_NS

# Derived wave speeds from action (c13 = 0 -> c_T = 1/sqrt(1-c13) = 1.0, c_EA1 = sqrt((c1-c3)/(2c1)) = 1.0):
c_T = 1.0 / np.sqrt(1.0 - c13)
c_EA1 = np.sqrt((c1 - c3) / (2.0 * c1))
c_sp_rad, c_sm_rad = schur_spin0_speeds(K_B, c2_mw, 2.5e13, K_2 + c_t * 2.5e13)

spec_pass = (abs(c_T - 1.0) < 1.0e-15) and (abs(c_EA1 - 1.0) < 1.0e-15) and (c_sp_rad >= 1.0) and (0.99 < c_sm_rad <= 1.0001) and ns_shield_pass

print(f"NS Screening (L_H=30 pc, ZERO switch): Delta_a2(NS)={delta_alpha_2_NS:.2e}, alpha_chi={alpha_NS_chi:.2e}")
print(f"Couplings (constant K_B={K_B:.1e}):     c14={c14:.4e}, alpha_1={alpha_1:+.3e}, alpha_2(MW)={alpha_2_exact:+.3e}")
print(f"PTA Note: unclustered bg floor = {dt_PTA_bg_ns:.2e} ns (see 00 Gate 4A for F-1 bound halo: 151.9-971.9 ns, 0.0276-0.1766 GeV/cm^3 < EPTA ~0.3)")
print("\n[1] Linearized 7-DOF Wave Spectrum at Binary Pulsar Radiation Scale (Schur Complement):")
print(f"  Spin-2 Tensor (+, x):     c_T / c     = {c_T:.15f}  (from c13 = {c13:.1e} -> GW170817)")
print(f"  Spin-1 Vector (2 modes):  c_EA1 / c   = {c_EA1:.15f}  (from c1=-c3=K_B -> 0 Cherenkov)")
print(f"  Spin-0 Fast   (1 mode):   c_(s,+) / c = {c_sp_rad:.3f}            (>= 1.0 -> 0 Cherenkov, foliation-causal)")
print(f"  Spin-0 Slow   (1 mode):   c_(s,-) / c = {c_sm_rad:.6f}         (UV luminal match c_t = 2.0)")
print(f"  -> [CONSISTENCY — 7-DOF Spectrum]: {'PASS' if spec_pass else 'FAIL'}")

mode_mix_factor = 1.0 / ((1.0 - (c_sm_rad / c_sp_rad)**2)**2)
dip_speed_factor = 2.0 / (c_EA1**3) + 1.0 / (c_sp_rad**3)

# Published 1-sigma uncertainties (J1738+0333 Freire+2012: 0.93 +/- 0.125 [F-7 fixed!]):
pulsars = [
    ("Hulse-Taylor B1913+16", 1.4398,   1.3886,   7.751939 * 3600.0, 0.6171334, 0.172, 0.166,  0.9983,   0.0016),
    ("Double Pulsar J0737",   1.338185, 1.248868, 2.454032 * 3600.0, 0.0877775, 0.160, 0.150,  0.999963, 0.000063),
    ("PSR-WD J1738+0333",     1.46,     0.181,    0.354791 * 86400., 3.4e-7,    0.175, 1.0e-4, 0.93,     0.125),
]

print("\n[2] Binary Pulsar Orbital Decay (EA Dipole w/ Weak-Field Sensitivity x1.0/1.6/2.0 Proxy [G-6]):")
all_wf_pass = True
all_sf16_pass = True
all_sf20_pass = True

for pname, m1, m2, Pb, e, C1, C2, obs_r, sig1 in pulsars:
    tol_2sig = 2.0 * sig1
    M = (m1 + m2) * M_sun
    v_c = (2.0 * np.pi * G_SI * M / (Pb * c_SI**3))**(1.0 / 3.0)
    pdot_val = pdot_gr(m1, m2, Pb, e)
    ecc_r = peters_mathews_dipole_f(e) / peters_mathews_f(e)

    k_rad = (4.0 * np.pi / Pb) / (c_sm_rad * c_SI)
    lam_eff_rad = (k_rad * L_H)**2
    quad_phi = (mode_mix_factor / (6.0 * lam_eff_rad)) * (1.0 / (c_sm_rad**5))
    A_quad = 1.0 + 0.5 * c14 + quad_phi

    base_sens = abs(alpha_1 - (2.0 / 3.0) * alpha_2_exact)
    print(f"  * {pname} (Pdot_GR={pdot_val:.3e}, quad_phi={quad_phi:.1e}, obs={obs_r:.6f} +/- {sig1:.4f} [1s]):")
    for label_sf, mult in [("Weak-field (1.0x)     ", 1.0), ("Strong-field (1.6x)   ", 1.6), ("Stiff-EOS SF (2.0x)   ", 2.0)]:
        s1 = mult * base_sens * (0.6 * C1)
        s2 = (mult if C2 > 0.01 else 1.0) * base_sens * (0.6 * C2)
        dip = (5.0 / (48.0 * c14)) * dip_speed_factor * (s1 - s2)**2 * (1.0 / v_c**2) * ecc_r
        pred = A_quad + dip
        z_score = abs(pred - obs_r) / sig1
        ok = abs(pred - obs_r) < tol_2sig
        if mult == 1.0:
            all_wf_pass = all_wf_pass and ok
        elif mult == 1.6:
            all_sf16_pass = all_sf16_pass and ok
        else:
            all_sf20_pass = all_sf20_pass and ok
        print(f"      {label_sf}: pred={pred:.6f} (dip=+{dip:.2e}, {z_score:.2f} sigma) -> {'PASS' if ok else 'FAIL'}")

overall = spec_pass and all_wf_pass and all_sf16_pass and all_sf20_pass
print("\n" + "=" * 90)
print(f">>> OVERALL VERDICT FOR FOLDER 02 (MASTER ACTION v4d — CONSISTENCY): {'PASS' if overall else 'FAIL'}")
print("=" * 90)
assert overall, "Folder 02 failed!"
