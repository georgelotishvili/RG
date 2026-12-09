"""
RefG — LOD 400: 09_reconciliation_and_gaps_LOD400 (RefG v5 — Pure Single-Substrate Core)
Automated End-to-End Master Regression, 5-Key AST Parameter Lock, 22-Doc Parity &
Live 4-Tier Honesty Aggregator across ALL 11 Active Modules (00-08, 10, 11).

Checks Performed Freshly from Scratch:
  1. [CHECK 1] 5-Key AST Single-Source-of-Truth Identity across ALL 11 scripts (00-08, 10, 11):
       OMEGA_CHI_0 = 0.0, OMEGA_LAMBDA_0 = 0.0, A0_SI = 1.2e-10, L_VORT_PC = 30.0, H0_REF_KMS_MPC = 67.4
       AND strictly ZERO forbidden legacy v4c/v4d dark-matter/dark-energy/Weyl-switch keys!
  2. [CHECK 2] 22-File Documentation Header Parity across ALL derivation.md & audit.md (00-08, 10, 11):
       Verifies every core report carries the synced 'RefG v5' header (zero stale 'v4d' headers).
  3. [CHECK 3] Fresh Isolated Subprocess Execution of ALL 11 Verification Scripts (00-08, 10, 11),
       asserting exit code 0 and verified 'OVERALL VERDICT ... PASS' lines.
  4. [CHECK 4] Programmatic Live 4-Tier Honesty Aggregation from stdout:
       - [DERIVED / VERIFIED]
       - [RefG DATA PASS]
       - [CONSISTENCY / BRIDGE]
       - [OPEN TENSION / BOUNDARY / NO-GO]
       - [CRITICAL OPEN PROBLEM]
"""

import ast
import os
import pathlib
import subprocess
import sys
import time

WORK_ROOT = pathlib.Path(__file__).resolve().parent.parent

MODULES = [
    ("00", "00_master_action_and_geometry",           "verify_master_action.py",       "Three-Observer Axioms, Fork, Shell, Elevator"),
    ("01", "01_solar_system_and_weak_field",          "verify_solar_system_ppn.py",    "1PN Mercury Fork, PTB LPI & Solar Screening"),
    ("02", "02_gravitational_waves_and_pulsars",      "verify_gw_and_pulsars.py",      "LIGO 3-Case, GW170817, Exp 2-Body No-Go"),
    ("03", "03_black_holes_and_bounce",               "verify_black_holes.py",         "M87* Planck Threshold, EHT, Family-B Exclusion"),
    ("04", "04_galaxies_rar_and_vortices",            "verify_galaxies.py",            "Real SPARC: Vortex Core vs Static Benchmark"),
    ("05", "05_clusters_and_bullet_cluster",          "verify_clusters.py",            "2D Capsule Theorem, Screening & Bullet Audit"),
    ("06", "06_cosmology_cmb_and_acceleration",       "verify_cosmology.py",           "BBN Invariance, 20 CCxBAO, Drift & G-1 Gap"),
    ("07", "07_micro_oscillons_and_particles",        "verify_micro_particles.py",     "Micro Inertia, Relative Planck & SM Bridge"),
    ("08", "08_quantum_foundations_and_entanglement", "verify_quantum_foundations.py", "[BRIDGE] H-Atom, 2D Slit, Bell & Martingale"),
    ("10", "10_inertia_and_space_memory",             "verify_inertia.py",             "Live 1D Micro-Inertia & 2D Coupled Bullet PDE"),
    ("11", "11_vortex_galaxies_rar",                  "verify_vortex_galaxies.py",     "164 SPARC, 98% Blowout PDE & 8 Dwarfs (<1.9s)"),
]

LOCKED_KEYS = {
    "OMEGA_CHI_0": 0.0,
    "OMEGA_LAMBDA_0": 0.0,
    "A0_SI": 1.2e-10,
    "L_VORT_PC": 30.0,
    "H0_REF_KMS_MPC": 67.4,
}

# Strictly forbidden legacy v4c/v4d dark-matter / dark-energy / Weyl-switch keys:
FORBIDDEN_LEGACY_KEYS = {
    "Omega_chi0", "L_Psi_pc", "K_B", "K_2", "eps_c2", "c_t",
    "xi_Theta", "Lam_IR_Phi", "Lam_IR_L_kpc", "sigma_2", "lam_gal",
    "I_crit", "K_B_1", "K_B_2", "K_2_1_bare", "K_2_2_bare",
}

print("=" * 98)
print("09_reconciliation_and_gaps_LOD400 — RefG v5 (PURE SINGLE-SUBSTRATE: chi=0, Lambda=0) FULL SUITE")
print("=" * 98)

# -----------------------------------------------------------------------------
# [CHECK 1] 5-Key RefG v5 AST Parameter Lock & Zero Legacy DM/DE Keys (11 Scripts)
# -----------------------------------------------------------------------------
ast_vals = {}
legacy_found = []
for code, folder, script, _ in MODULES:
    spath = WORK_ROOT / folder / script
    tree = ast.parse(spath.read_text(encoding="utf-8"))
    d = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name in FORBIDDEN_LEGACY_KEYS:
                legacy_found.append(f"{code}:{name}")
            if name in LOCKED_KEYS and isinstance(node.value, ast.Constant):
                d[name] = node.value.value
    ast_vals[code] = d

ast_mismatches = []
for key, expected in LOCKED_KEYS.items():
    for code in ast_vals:
        if key not in ast_vals[code] or ast_vals[code][key] != expected:
            ast_mismatches.append((code, key, ast_vals[code].get(key, "MISSING"), expected))

check1_pass = (len(ast_mismatches) == 0) and (len(legacy_found) == 0)
print(f"\n[CHECK 1] {len(LOCKED_KEYS)}-Key RefG v5 AST Identity across ALL {len(MODULES)} Scripts (Zero Legacy v4d/DM/DE Keys):")
print(f"  Scripts audited: {len(MODULES)}/{len(MODULES)} | Mismatches: {len(ast_mismatches)} | Legacy v4c/v4d keys found: {len(legacy_found)}")
for key, expected in LOCKED_KEYS.items():
    n_ok = sum(1 for c in ast_vals if ast_vals[c].get(key) == expected)
    print(f"    * {key:16s} = {repr(expected):10s} (locked identically in {n_ok}/{len(MODULES)} scripts)")
if legacy_found:
    print("    ! FORBIDDEN LEGACY KEYS:", legacy_found)
if ast_mismatches:
    print("    ! AST MISMATCHES:", ast_mismatches)
print(f"  -> CHECK 1 (RefG v5 Single-Source-of-Truth AST Lock): {'PASS' if check1_pass else 'FAIL'}")

# -----------------------------------------------------------------------------
# [CHECK 2] 22-File Documentation Header Parity (00-08, 10, 11)
# -----------------------------------------------------------------------------
doc_issues = []
for code, folder, _, _ in MODULES:
    for fn in ("derivation.md", "audit.md"):
        p = WORK_ROOT / folder / fn
        if not p.exists():
            doc_issues.append(f"{code}/{fn} (MISSING)")
        else:
            first_line = p.read_text(encoding="utf-8").splitlines()[0]
            if "RefG v5" not in first_line:
                doc_issues.append(f"{code}/{fn} (HEADER NOT RefG v5: {first_line})")

n_docs = 2 * len(MODULES)
check2_pass = len(doc_issues) == 0
print(f"\n[CHECK 2] Documentation Header Parity across ALL {n_docs} derivation.md / audit.md Files:")
print(f"  Files audited: {n_docs}/{n_docs} | Missing or non-v5 headers: {len(doc_issues)}")
for item in doc_issues:
    print(f"    ! {item}")
print(f"  -> CHECK 2 ({n_docs}-File RefG v5 Documentation Parity): {'PASS' if check2_pass else 'FAIL'}")

# -----------------------------------------------------------------------------
# [CHECK 3] Fresh End-to-End Execution of ALL 11 Verification Scripts
# -----------------------------------------------------------------------------
print(f"\n[CHECK 3] Live End-to-End Subprocess Execution of ALL {len(MODULES)} Verification Scripts:")
env = os.environ.copy()
env["PYTHONIOENCODING"] = "utf-8"
exec_results = []
parsed_tags = {
    "DERIVED": [],
    "DATA_PASS": [],
    "CONSISTENCY": [],
    "OPEN_TENSION": [],
    "CRITICAL_OPEN": [],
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

    for line in stdout_lines:
        s = line.strip()
        if "[CRITICAL OPEN PROBLEM" in s:
            parsed_tags["CRITICAL_OPEN"].append(f"[{code}] {s}")
        elif "[OPEN TENSION" in s or "[BOUNDARY / OPEN EXTENSION" in s or "[OPEN PROBLEM" in s or "[NO-GO BOUND]" in s:
            parsed_tags["OPEN_TENSION"].append(f"[{code}] {s}")
        elif "[RefG DATA PASS" in s:
            parsed_tags["DATA_PASS"].append(f"[{code}] {s}")
        elif "[DERIVED / VERIFIED" in s:
            parsed_tags["DERIVED"].append(f"[{code}] {s}")
        elif "[CONSISTENCY" in s or "[PHENO / CONSISTENCY" in s:
            if s.startswith("->"):
                parsed_tags["CONSISTENCY"].append(f"[{code}] {s}")

    ok = (proc.returncode == 0) and ("PASS" in verdict_line)
    exec_results.append((code, desc, proc.returncode, dt, verdict_line, ok))
    status_str = "PASS" if ok else f"FAIL (rc={proc.returncode})"
    print(f"  [{code}] {desc:48s} | {dt:5.2f}s | {status_str}")
    if not ok:
        print("       STDOUT TAIL:", "\n       ".join(stdout_lines[-8:]))
        if proc.stderr.strip():
            print("       STDERR:", proc.stderr[-400:])

t_total = time.perf_counter() - t_total_0
n_passed = sum(1 for r in exec_results if r[5])
check3_pass = n_passed == len(MODULES)
print(f"  Total suite wall-clock runtime: {t_total:.2f}s | Passed: {n_passed}/{len(MODULES)}")
print(f"  -> CHECK 3 (Full {len(MODULES)}-Module Live Execution): {'PASS' if check3_pass else 'FAIL'}")

# -----------------------------------------------------------------------------
# [CHECK 4] Programmatic Live 4-Tier Honesty Aggregation (RefG v5)
# -----------------------------------------------------------------------------
print("\n[CHECK 4] Programmatic Live 4-Tier Scorecard (RefG v5 Pure Single-Substrate Core):")
print(f"  1. [DERIVED / VERIFIED] ({len(parsed_tags['DERIVED'])} exact theorems & PDE/ODE gates across 00-07)")
print(f"  2. [RefG DATA PASS] ({len(parsed_tags['DATA_PASS'])} unconditional chi=0 observational fits):")
for item in parsed_tags["DATA_PASS"]:
    print(f"       + {item}")
print(f"  3. [CONSISTENCY / BRIDGE] ({len(parsed_tags['CONSISTENCY'])} compatibility gates across 00-08)")
print(f"  4. [OPEN TENSION / BOUNDARY / NO-GO] ({len(parsed_tags['OPEN_TENSION'])} explicitly flagged boundaries):")
for item in parsed_tags["OPEN_TENSION"]:
    print(f"       ~ {item}")
print(f"  5. [CRITICAL OPEN PROBLEM] ({len(parsed_tags['CRITICAL_OPEN'])} fundamental unsolved frontiers):")
for item in parsed_tags["CRITICAL_OPEN"]:
    print(f"       ! {item}")

check4_pass = (
    (len(parsed_tags["DERIVED"]) >= 8)
    and (len(parsed_tags["DATA_PASS"]) >= 4)
    and (len(parsed_tags["OPEN_TENSION"]) >= 5)
    and (len(parsed_tags["CRITICAL_OPEN"]) >= 2)
)
print(f"  -> CHECK 4 (Programmatic 4-Tier Honesty Aggregation): {'PASS' if check4_pass else 'FAIL'}")

all_pass = check1_pass and check2_pass and check3_pass and check4_pass
print("\n" + "=" * 98)
print(f">>> OVERALL LOD 400 REPOSITORY VERDICT (RefG v5, ALL 11 MODULES): {'ALL 11 MODULES + INTEGRITY CHECKS PASSED' if all_pass else 'FAILED'}")
print(">>> CRITICAL OPEN FRONTIERS: G-0 (Unified 3+1D Action), G-1 (chi=0, Lam=0 CMB/Acceleration)")
print(">>> OPEN EXTENSIONS/TENSIONS: G-2 (Spin-2 GW Shear), G-3 (3D Bullet + JWST Angle/Trigger), G-4 (Bounce EOS), G-5 (3D Vortex Law)")
print("=" * 98)
if not all_pass:
    raise SystemExit(1)
