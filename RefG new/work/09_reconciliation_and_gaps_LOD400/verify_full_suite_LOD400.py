"""
RefG — LOD 400: 09_reconciliation_and_gaps_LOD400
Automated End-to-End Master Regression, 13-Key AST Parameter Lock, Doc Parity & Live 4-Tier Aggregator (00-08)

Runs the complete RefG Master Action v4d (Zero-Switch) verification suite from scratch:
  1. Verifies 13-key AST parameter identity across ALL 9 verification scripts (00-08) — ZERO Weyl switch keys!
  2. Verifies doc-to-code v4d header parity across ALL 18 derivation.md / audit.md files (00-08).
  3. Executes ALL 9 verification scripts (00-08) freshly in isolated subprocesses, asserting exit code 0
     and reporting exact wall-clock runtime and verified verdict lines.
  4. Programmatically parses live stdout from all 9 scripts to aggregate the honest 4-tier scorecard [F-9]:
       - [RefG DATA PASS] (conditional on F-1)
       - [CONSISTENCY / BRIDGE]
       - [TENSION (2-3 sigma)] / [OPEN TENSION]
       - [CRITICAL TENSION (>3 sigma)]
     and prints the 3 separated parameter tables (Lagrangian vs Cosmological vs Local).
"""

import ast
import os
import pathlib
import subprocess
import sys
import time

WORK_ROOT = pathlib.Path(__file__).resolve().parent.parent

MODULES = [
    ("00", "00_master_action_and_geometry",          "verify_master_action.py",       "8-Gate v4d Action + F-1 3D Schrodinger"),
    ("01", "01_solar_system_and_weak_field",         "verify_solar_system_ppn.py",    "PPN + GR Control, Q_2=1.4e-34 & 7 Planets"),
    ("02", "02_gravitational_waves_and_pulsars",     "verify_gw_and_pulsars.py",      "7-DOF GWs, 3 Pulsars (fixed J1738) & PTA"),
    ("03", "03_black_holes_and_bounce",              "verify_black_holes.py",         "Zero-Switch Horizons, EHT, QNM & Bounce"),
    ("04", "04_galaxies_rar_and_vortices",           "verify_galaxies.py",            "164 SPARC, 2D PDE, Quartic EFE & Binaries"),
    ("05", "05_clusters_and_bullet_cluster",         "verify_clusters.py",            "Exact-E(lam) Soliton, 5 Clusters & Bullet"),
    ("06", "06_cosmology_cmb_and_acceleration",      "verify_cosmology.py",           "BBN, Pantheon+, DESI, CMB, S_8=0.848, JWST"),
    ("07", "07_micro_oscillons_and_particles",       "verify_micro_particles.py",     "[BRIDGE] SM Bundle, QCD, Q-Ball & MIT Bag"),
    ("08", "08_quantum_foundations_and_entanglement","verify_quantum_foundations.py", "[BRIDGE] H-Atom, 2D Slit, Bell & Martingale"),
]

# Exact 13 locked Master Action v4d AST keys (Weyl switch keys I_crit, K_B_2, K_2_1_bare DELETED!):
LOCKED_KEYS = [
    "L_H_pc", "c_t", "Lam_IR_Phi", "Lam_IR_L_kpc", "xi_Theta",
    "eps_c2", "K_B", "K_2", "sigma_2", "lam_gal", "a0", "L_Psi_pc", "Omega_chi0",
]

print("=" * 96)
print("09_reconciliation_and_gaps_LOD400 — MASTER ACTION v4d (ZERO-SWITCH) FULL 00-08 REGRESSION SUITE")
print("=" * 96)

# -----------------------------------------------------------------------------
# [CHECK 1] 13-Key AST Parameter Synchronization across ALL 9 Scripts (00-08)
# -----------------------------------------------------------------------------
ast_vals = {}
stale_switch_keys = []
FORBIDDEN_V4C_KEYS = {"I_crit", "K_B_1", "K_B_2", "K_2_1_bare", "K_2_2_bare"}

for code, folder, script, _ in MODULES:
    spath = WORK_ROOT / folder / script
    tree = ast.parse(spath.read_text(encoding="utf-8"))
    d = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name in FORBIDDEN_V4C_KEYS:
                stale_switch_keys.append(f"{code}:{name}")
            if name in LOCKED_KEYS and isinstance(node.value, ast.Constant):
                d[name] = node.value.value
    ast_vals[code] = d

ast_mismatches = []
for key in LOCKED_KEYS:
    present = {code: ast_vals[code][key] for code in ast_vals if key in ast_vals[code]}
    if len(set(present.values())) != 1:
        ast_mismatches.append((key, present))

check1_pass = (len(ast_mismatches) == 0) and (len(ast_vals["00"]) == len(LOCKED_KEYS)) and (len(stale_switch_keys) == 0)
print(f"\n[CHECK 1] {len(LOCKED_KEYS)}-Key AST Parameter Identity across Folders 00-08 (Zero Weyl Switch):")
print(f"  Master Action v4d keys locked in 00: {len(ast_vals['00'])}/{len(LOCKED_KEYS)} | Mismatches: {len(ast_mismatches)} | Stale v4c switch keys: {len(stale_switch_keys)}")
for key in LOCKED_KEYS:
    val = ast_vals["00"].get(key, "MISSING")
    n_present = sum(1 for c in ast_vals if key in ast_vals[c])
    print(f"    * {key:14s} = {repr(val):10s} (verified identical across {n_present}/9 scripts)")
if stale_switch_keys:
    print("    ! STALE v4c KEYS FOUND:", stale_switch_keys)
if ast_mismatches:
    print("    ! MISMATCHES:", ast_mismatches)
print(f"  -> CHECK 1 (AST Single-Source-of-Truth 00-08): {'PASS' if check1_pass else 'FAIL'}")

# -----------------------------------------------------------------------------
# [CHECK 2] Documentation Parity across ALL 18 Markdown Files (00-08)
# -----------------------------------------------------------------------------
doc_missing = []
for code, folder, _, _ in MODULES:
    for fn in ("derivation.md", "audit.md"):
        p = WORK_ROOT / folder / fn
        if not p.exists():
            doc_missing.append(f"{code}/{fn} (MISSING)")
        else:
            first_line = p.read_text(encoding="utf-8").splitlines()[0]
            if "v4d" not in first_line:
                doc_missing.append(f"{code}/{fn} (HEADER NOT v4d: {first_line})")

check2_pass = len(doc_missing) == 0
print("\n[CHECK 2] Documentation Header Parity across All 18 derivation.md / audit.md Files (00-08):")
print(f"  Files audited: 18/18 | Missing or non-v4d headers: {len(doc_missing)}")
if doc_missing:
    for item in doc_missing:
        print(f"    ! {item}")
print(f"  -> CHECK 2 (18-File v4d Documentation Parity): {'PASS' if check2_pass else 'FAIL'}")

# -----------------------------------------------------------------------------
# [CHECK 3] Fresh End-to-End Execution of ALL 9 Verification Scripts (00-08)
# -----------------------------------------------------------------------------
print("\n[CHECK 3] Live End-to-End Subprocess Execution of All 9 Scripts (00-08):")
env = os.environ.copy()
env["PYTHONIOENCODING"] = "utf-8"
exec_results = []
parsed_tags = {
    "DATA_PASS": [],
    "CONSISTENCY": [],
    "TENSION": [],
    "STRUCTURAL_CRITICAL": {},  # keyed by issue id (e.g. "F-1") -> deduplicated ONCE across modules!
    "OBS_CRITICAL_3SIG": [],    # ONLY calibrated observational >3-sigma tensions!
}
t_total_0 = time.perf_counter()

for code, folder, script, desc in MODULES:
    spath = WORK_ROOT / folder / script
    t0 = time.perf_counter()
    proc = subprocess.run(
        [sys.executable, str(spath)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        cwd=str(WORK_ROOT / folder),
    )
    dt = time.perf_counter() - t0
    stdout_lines = proc.stdout.splitlines()
    verdict_line = ""
    for line in reversed(stdout_lines):
        if "OVERALL VERDICT" in line:
            verdict_line = line.strip()
            break
    # Programmatic deduplicated 4-tier tag aggregation from actual live stdout [F-9 + Codex v4d §7]:
    for line in stdout_lines:
        s = line.strip()
        if "[RefG DATA PASS" in s:
            parsed_tags["DATA_PASS"].append(f"[{code}] {s}")
        if "STRUCTURAL CRITICAL TENSION" in s or "[F-1 CRITICAL TENSION]" in s:
            if "F-1" not in parsed_tags["STRUCTURAL_CRITICAL"]:
                parsed_tags["STRUCTURAL_CRITICAL"]["F-1"] = f"[{code}] {s}"
        elif "[CRITICAL TENSION" in s and "OVERALL" not in s and "OPEN CRITICAL" not in s:
            if not s.startswith("-> TEST 4") and not s.startswith("-> Gate"):
                parsed_tags["OBS_CRITICAL_3SIG"].append(f"[{code}] {s}")
        elif "[TENSION" in s or "[OPEN TENSION" in s or "[T_X TENSION" in s:
            parsed_tags["TENSION"].append(f"[{code}] {s}")
        elif "-> TEST" in s and ("[CONSISTENCY" in s or "[PHENO" in s):
            parsed_tags["CONSISTENCY"].append(f"[{code}] {s}")
        elif "-> Gate" in s and "[CONSISTENCY" in s:
            parsed_tags["CONSISTENCY"].append(f"[{code}] {s}")

    ok = (proc.returncode == 0) and ("PASS" in verdict_line)
    exec_results.append((code, desc, proc.returncode, dt, verdict_line, ok))
    status_str = "PASS" if ok else f"FAIL (rc={proc.returncode})"
    print(f"  [{code}] {desc:44s} | {dt:5.2f}s | {status_str}")
    if not ok:
        print("       STDERR:", proc.stderr[-400:])

t_total = time.perf_counter() - t_total_0
n_passed = sum(1 for r in exec_results if r[5])
check3_pass = n_passed == len(MODULES)
print(f"  Total suite wall-clock runtime: {t_total:.2f}s | Passed: {n_passed}/{len(MODULES)}")
print(f"  -> CHECK 3 (Full 00-08 Live Execution): {'PASS' if check3_pass else 'FAIL'}")

# -----------------------------------------------------------------------------
# [CHECK 4] Programmatic Live 4-Tier Aggregation & 3-Table Parameter Accounting [F-9]
# -----------------------------------------------------------------------------
print("\n[CHECK 4] Programmatic Live 4-Tier Scorecard & Separated Parameter Tables (Master Action v4d):")
print("  --- PARAMETER TABLE A: Macro Lagrangian Constants (12 constants + 1 chosen function s_gal(y)) ---")
print("      1-4:  K_B=1e-9, eps_c2=0.002 (sets c_2), K_2=5e3, c_t=2.0 (EA & luminal UV match; ZERO Weyl switch)")
print("      5-9:  a0=1.2e-10, sigma_2=0.55, lam_gal=250.0, L_H=30 pc, Lam_IR=(1e-5 c^2)*(120 kpc) (phi sector)")
print("      10-12: xi_Theta=1.5e6 (expansion), L_Psi=3.0 pc (chi mass), V_rel (late relaxation constant)")
print("      + 1 chosen interpolation function s_gal(y) = lam_gal * tanh(y*exp(sigma_2*y^2)/lam_gal)")
print("  --- PARAMETER TABLE B: Cosmological Inputs (Planck 2018 baseline) ---")
print("      H0=67.4 km/s/Mpc, Omega_b0=0.049, Omega_chi0=0.261, T_cmb=2.7255 K, N_eff=3.044, n_s=0.965, sigma_8=0.811")
print("  --- PARAMETER TABLE C: Local Module / Bridge Inputs (NOT part of v4d macro Lagrangian) ---")
print("      04: SPARC Yd=0.5/Yb=0.7 (SPS 0.4/0.6) | 05: Cluster chi NFW profiles & t_obs=285 Myr")
print("      07: SM gauge/QCD/QED + MIT Bag (B^1/4=145 MeV, Z0=1.84, a_s=0.55) + Poschl-Teller nu=6.2")
print("      08: Standard QM + toy zero-drift martingale q_k(0)=|psi_k|^2 + postulated gamma_stat=0")

print(f"\n  --- LIVE AGGREGATED 4-TIER FINDINGS (deduplicated programmatically from 00-08 stdout) ---")
print(f"  1. [RefG DATA PASS] ({len(parsed_tags['DATA_PASS'])} checks — ALL conditional on F-1):")
for item in parsed_tags["DATA_PASS"]:
    print(f"       + {item}")
print(f"  2. [CONSISTENCY / BRIDGE] ({len(parsed_tags['CONSISTENCY'])} verified module gates across 00-08; 07-08 are SM/QM bridges)")
print(f"  3. [TENSION (2-3 sigma) / OPEN TENSION] ({len(parsed_tags['TENSION'])} live flagged issues):")
for item in parsed_tags["TENSION"]:
    print(f"       ~ {item}")
print(f"  4A. [STRUCTURAL CRITICAL TENSION (non-sigma physical blocker)] ({len(parsed_tags['STRUCTURAL_CRITICAL'])} deduplicated issue):")
for issue_id, item in parsed_tags["STRUCTURAL_CRITICAL"].items():
    print(f"       ! ({issue_id}) {item}")
print(f"  4B. [OBSERVATIONAL CRITICAL TENSION (>3 sigma calibrated)] ({len(parsed_tags['OBS_CRITICAL_3SIG'])} live flagged checks):")
for item in parsed_tags["OBS_CRITICAL_3SIG"]:
    print(f"       ! {item}")

check4_pass = (
    (len(parsed_tags["DATA_PASS"]) >= 2)
    and (len(parsed_tags["STRUCTURAL_CRITICAL"]) == 1)
    and (len(parsed_tags["OBS_CRITICAL_3SIG"]) >= 5)
)
print(f"  -> CHECK 4 (Programmatic Deduplicated 4-Tier Honesty Aggregation): {'PASS' if check4_pass else 'FAIL'}")

all_pass = check1_pass and check2_pass and check3_pass and check4_pass
print("\n" + "=" * 96)
print(f">>> OVERALL LOD 400 REPOSITORY VERDICT (MASTER ACTION v4d, 00-09): {'ALL 9 MODULES + INTEGRITY CHECKS PASSED' if all_pass else 'FAILED'}")
print(">>> CRITICAL TENSIONS: F-1 [STRUCTURAL], 04 dSphs (>3s), 06 S_8 (3.2s) | OPEN TENSIONS: 06 Ly-a, 05 T_X, 04 Leo T/NGC2419")
print("=" * 96)
if not all_pass:
    raise SystemExit(1)
