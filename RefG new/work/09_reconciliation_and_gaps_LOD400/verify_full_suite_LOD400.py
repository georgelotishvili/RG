"""RefG LOD 400 regression suite.

Checks 1–4 retain the RefG v5 contract for 00–08, 10 and 11. Check 5
runs the independently versioned checks in 12 and 13, using the source
fingerprints in their audits. --mutations adds six negative controls for
Module 12 and twenty-one for Module 13. A run checks only the stated domains.
"""

import argparse
import ast
import hashlib
import os
import pathlib
import re
import subprocess
import sys
import time

WORK_ROOT = pathlib.Path(__file__).resolve().parent.parent

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--mutations", action="store_true",
                    help="also run the in-memory negative controls of Modules 12 and 13")
args = parser.parse_args()
if not __debug__:
    parser.error("Run without -O to keep assertions enabled.")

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

# The later modules use assertion-based scripts and audit tables. The v5
# constants and stdout verdicts apply only to the MODULES group above.
V6_MODULES = {
    "12": ("12_substrate_dynamical_law_G0", (
        "test1_coframe_elasticity_spectrum.py",
        "test2_exact_healthy_branches_and_spherical.py",
        "test3_scalar_coframe_and_nonmetricity.py",
        "test4_scalar_boundary_radial.py",
        "test5_complete_G0_proofs.py",
        "verify_G0.py",
        "verify_hamiltonian_and_asymptotics.py",
        "verify_radial_boost_and_tdiff.py",
        "verify_type8_and_pg_horizon.py",
    )),
    "13": ("13_tdiff_and_local_cosmic_matching", (
        "test1_tdiff_exact_equations_and_local_mass.py",
        "test2_local_cosmic_matching_v6_and_tdiff.py",
        "test3_coupled_selfgravity_and_observables.py",
        "test4_vacuum_transport_and_geometry.py",
        "test5_mass_history_and_m87.py",
        "test6_finite_branches_and_radial_evolution.py",
        "verify_M13.py",
    )),
}
MUTATION_SCRIPT = "run_mutation_checks.py"
MUTATION_COUNTS = {"12": 6, "13": 21}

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
print("RefG LOD 400 | v5 core and local gravity / v6 checks")
print("=" * 98)

# -----------------------------------------------------------------------------
# [CHECK 1] 5-Key RefG v5 AST Parameter Lock & Zero Legacy DM/DE Keys (11 Scripts)
# -----------------------------------------------------------------------------
ast_vals = {}
legacy_found = []
for code, folder, script, _ in MODULES:
    spath = WORK_ROOT / folder / script
    try:
        tree = ast.parse(spath.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, UnicodeError) as exc:
        print(f"  [{code}] Cannot read or parse {script}: {exc}")
        ast_vals[code] = {}
        continue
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
            first_line = p.read_text(encoding="utf-8").partition("\n")[0]
            if "RefG v5" not in first_line:
                doc_issues.append(f"{code}/{fn} (HEADER NOT RefG v5: {first_line})")

n_docs = 2 * len(MODULES)
check2_pass = len(doc_issues) == 0
print(f"\n[CHECK 2] RefG v5 headers in {n_docs} derivation.md / audit.md files:")
print(f"  Files audited: {n_docs}/{n_docs} | Missing or non-v5 headers: {len(doc_issues)}")
for item in doc_issues:
    print(f"    ! {item}")
print(f"  -> CHECK 2 ({n_docs}-File RefG v5 Documentation Parity): {'PASS' if check2_pass else 'FAIL'}")

# -----------------------------------------------------------------------------
# [CHECK 3] Fresh End-to-End Execution of ALL 11 Verification Scripts
# -----------------------------------------------------------------------------
print(f"\n[CHECK 3] Live execution of {len(MODULES)} RefG v5 scripts:")
env = os.environ.copy()
env["PYTHONIOENCODING"] = "utf-8"
env.pop("PYTHONOPTIMIZE", None)


def run_script(path, *, strict=False):
    options = ["-B", "-X", "utf8"]
    if strict:
        options.extend(["-W", "error"])
    return subprocess.run(
        [sys.executable, *options, str(path)], cwd=path.parent, env=env,
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )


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
    if not spath.parent.is_dir():
        print(f"  [{code}] FAIL: missing directory {folder}")
        continue
    proc = run_script(spath)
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

    ok = proc.returncode == 0 and verdict_line.endswith(": PASS")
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
print(f"  v5 execution time: {t_total:.2f}s | Passed: {n_passed}/{len(MODULES)}")
print(f"  -> CHECK 3 (v5 execution): {'PASS' if check3_pass else 'FAIL'}")

# -----------------------------------------------------------------------------
# [CHECK 4] Aggregate the five categories printed by v5 scripts.
# -----------------------------------------------------------------------------
print("\n[CHECK 4] RefG v5 output categories")
print(f"  1. [DERIVED / VERIFIED] ({len(parsed_tags['DERIVED'])} reported checks)")
print(f"  2. [RefG DATA PASS] ({len(parsed_tags['DATA_PASS'])} reported data checks):")
for item in parsed_tags["DATA_PASS"]:
    print(f"       + {item}")
print(f"  3. [CONSISTENCY / BRIDGE] ({len(parsed_tags['CONSISTENCY'])} reported checks)")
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
print(f"  -> CHECK 4 (v5 output tags): {'PASS' if check4_pass else 'FAIL'}")


def audit_issues(code, directory, required):
    """Check module headers and match each script to its own audit row."""
    issues = []
    reports = {}
    for name in ("derivation.md", "audit.md"):
        try:
            reports[name] = (directory / name).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            issues.append(str(exc))
            continue
        if not re.match(rf"^# Module {code}:? +\S", reports[name]):
            issues.append(f"Unexpected or missing header in {name}")

    rows = re.findall(
        r"^\| \[[^\]]+\]\(([^()]+\.py)\) \|.*?\| `([A-Fa-f0-9]{12})` \|\s*$",
        reports.get("audit.md", ""), re.MULTILINE,
    )
    manifest = dict(rows)
    if len(manifest) != len(rows):
        issues.append("Duplicate script in audit.md")
    for name in sorted(set(manifest) - set(required)):
        issues.append(f"Unregistered script in audit.md: {name}")
    for name in required:
        try:
            actual = hashlib.sha256((directory / name).read_bytes()).hexdigest()[:12]
        except OSError as exc:
            issues.append(str(exc))
            continue
        if actual != manifest.get(name, "").lower():
            issues.append(f"Missing or stale SHA-256 prefix for {name}: expected {actual.upper()}")
    return issues


def run_extension(code, directory, name):
    started = time.perf_counter()
    path = directory / name
    if not path.is_file():
        print(f"  [{code}] {name} | FAIL (missing file)")
        return False
    proc = run_script(path, strict=True)
    ok = proc.returncode == 0
    if name == MUTATION_SCRIPT:
        n = MUTATION_COUNTS[code]
        ok = ok and f"Module {code} mutation checks passed: {n}/{n}" in proc.stdout.splitlines()
    seconds = time.perf_counter() - started
    print(f"  [{code}] {name:48s} | {seconds:5.2f}s | {'PASS' if ok else 'FAIL'}", flush=True)
    if not ok or name == MUTATION_SCRIPT:
        print("\n".join(proc.stdout.splitlines()[-8:]))
    if not ok and proc.stderr:
        print(proc.stderr[-1200:])
    return ok


print("\n[CHECK 5] Modules 12 and 13 | reports, SHA-256 prefixes and strict execution")
check5_pass = True
extension_passed = 0
for code, (folder, scripts) in V6_MODULES.items():
    directory = WORK_ROOT / folder
    required = scripts + (MUTATION_SCRIPT,)
    issues = audit_issues(code, directory, required)
    print(f"  [{code}] Documentation and script fingerprints: {'FAIL' if issues else 'PASS'}")
    for issue in issues:
        print(f"       ! {issue}")
    passed = sum(run_extension(code, directory, name) for name in scripts)
    extension_passed += passed
    check5_pass &= not issues and passed == len(scripts)
    print(f"  [{code}] Standard checks passed: {passed}/{len(scripts)}")
print(f"  -> CHECK 5 (v6): {'PASS' if check5_pass else 'FAIL'}")

mutation_ok = True
if args.mutations:
    print("\n[OPTIONAL] Negative controls in Modules 12 and 13")
    for code, (folder, _) in V6_MODULES.items():
        mutation_ok &= run_extension(code, WORK_ROOT / folder, MUTATION_SCRIPT)
else:
    print("  Negative controls skipped. Use --mutations to include them.")

all_pass = all((check1_pass, check2_pass, check3_pass, check4_pass, check5_pass, mutation_ok))
standard_count = len(MODULES) + sum(len(scripts) for _, scripts in V6_MODULES.values())
print("\n" + "=" * 98)
print(f">>> STANDARD SCRIPTS PASSED: {n_passed + extension_passed}/{standard_count} "
      f"across {len(MODULES) + len(V6_MODULES)} modules")
print(f">>> OVERALL LOD 400 REGRESSION VERDICT: {'PASS' if all_pass else 'FAIL'}")
print(">>> G-0 remains OPEN. The local vacuum and finite-density calculations have different domains.")
print(">>> See gaps_and_roadmap.md for the versioned open problems.")
print("=" * 98)
if not all_pass:
    raise SystemExit(1)
