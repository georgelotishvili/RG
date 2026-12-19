"""Reproduce the six negative checks from the Module 12 audit in memory.

Run with python -B -X utf8 -W error run_mutation_checks.py. Each original
script must pass. Each single change must trip its designated assertion.
"""

import io
import traceback
from contextlib import redirect_stdout
from pathlib import Path
from typing import NamedTuple


class Mutation(NamedTuple):
    label: str
    original: str
    replacement: str
    expected_assertion: str


EXCEPTIONAL = "L_exception = sp.expand(L_real.subs(da, sp.Rational(9, 2)))"
CHECKS = {
    "test3_scalar_coframe_and_nonmetricity.py": [
        Mutation("remove scalar mass",
                 "L_phi_kin - m_q**2 * phi_s**2/2", "L_phi_kin",
                 "assert sp.simplify(L_phi_eff - expected_phi) == 0"),
        Mutation("remove dust source",
                 "L_sc.subs(w, 0)/2 + s00*rho_s", "L_sc.subs(w, 0)/2",
                 "assert sp.cancel(gamma_td - (C - A**2)/(C + A**2)) == 0"),
    ],
    "test4_scalar_boundary_radial.py": [
        Mutation("drop radial potential",
                 "- e_sph*V\n", "+ 0*V\n",
                 "assert sp.simplify(L_original - L_st + sp.diff(xi*M_Pl*ph*flux/2, r)) == 0"),
    ],
    "test5_complete_G0_proofs.py": [
        Mutation("change current normalization",
                 "current = -2*T01_phys / M_Pl**2", "current = T01_phys / M_Pl**2",
                 "assert sp.expand(L_int - s01*current) == 0"),
    ],
    "verify_G0.py": [
        Mutation("add a quadratic multiplier term at da=9/2",
                 EXCEPTIONAL, EXCEPTIONAL + " + Zz**2",
                 "assert sp.expand(L_exception + dv*(dx-Yz)**2/2 - Zz*(Xz-dy)) == 0"),
        Mutation("freeze the time dependence of B",
                 'B_f = sp.Function("B")(t_s, r_s)', 'B_f = sp.Function("B")(r_s)',
                 "assert sp.expand(probe-target) == 0"),
    ],
}


def run_script(path, source):
    code = compile(source, str(path), "exec", dont_inherit=True)
    with redirect_stdout(io.StringIO()):
        exec(code, {"__name__": "__main__", "__file__": str(path)})


def check_mutation(path, source, case):
    if source.count(case.original) != 1:
        raise RuntimeError(f"{path.name} has no unique mutation site for {case.label}")
    changed = source.replace(case.original, case.replacement, 1)
    # Match assertion text so inserted comments and line shifts are harmless.
    lines = [i for i, line in enumerate(changed.splitlines(), 1)
             if line.strip() == case.expected_assertion]
    if len(lines) != 1:
        raise RuntimeError(f"{path.name} has no unique assertion for {case.label}")
    try:
        run_script(path, changed)
    except AssertionError as exc:
        frame = traceback.extract_tb(exc.__traceback__)[-1]
        if frame.filename != str(path) or frame.lineno != lines[0]:
            raise
        print(f"[PASS] {case.label} detected at {path.name}:{frame.lineno}")
    else:
        raise AssertionError(f"Mutation escaped detection in {path.name}: {case.label}")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep the tested assertions active.")
    root = Path(__file__).resolve().parent
    count = 0
    for filename, cases in CHECKS.items():
        path = root / filename
        source = path.read_text(encoding="utf-8")
        run_script(path, source)
        for case in cases:
            check_mutation(path, source, case)
            count += 1
    if count != 6:
        raise RuntimeError(f"Expected six mutation checks, ran {count}")
    print(f"Module 12 mutation checks passed: {count}/6")


if __name__ == "__main__":
    main()
