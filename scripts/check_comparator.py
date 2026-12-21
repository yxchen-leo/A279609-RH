"""Check the independent specifications against Solution in Lean.

This checks all thirteen obligations locally. Palomar runs a separate
Comparator and independent kernels against the submitted commit.
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _project import (
    ALLOWED, LEAN, TARGETS, check_version, config, proof_graph, read, require,
    run_lean_text, verify_axioms,
)

ARGS = {
    "shifted": " k",
    "excursions": " h",
    "growth": " hm hn hmn hadj hm100 hn65536 hl hr",
    "exception": " rh hm hn hlt hadj",
    "first_scaled_drop": " start offset h",
    "scaled_failure": " start offset h",
}


def restated():
    return [n.replace("A279609Registry.", "A279609Readback.") for n in TARGETS]


def independent_target():
    cfg = config()
    require(
        cfg["challenge_module"] == "Challenge"
        and cfg["solution_module"] == "Solution"
        and cfg["theorem_names"] == list(TARGETS)
        and cfg["definition_names"] == []
        and set(cfg["permitted_axioms"]) == ALLOWED,
        "Review the changed comparator targets",
    )
    proof_graph()
    src = read(LEAN / "Challenge.lean")
    require(
        src.startswith("module\n") and src.count("  sorry\n") == len(TARGETS),
        "Unexpected specification",
    )
    imports = re.findall(r"(?m)^\s*(?:(?:public|private|meta) +)*import\s+(\S+)", src)
    require(imports == ["Mathlib"], "Challenge must be independent")
    names = re.findall(r"(?m)^theorem (\w+)", src)
    require(
        ["A279609Registry." + n for n in names] == list(TARGETS),
        "Challenge declaration order differs from the configuration",
    )
    # Preserve the statement and definitions under fresh names. Replace only
    # the specification holes and supply the local binders of each theorem.
    spec = src.replace("A279609Registry", "A279609Readback")
    spec = spec.replace("public import Mathlib\n", "public import Solution\n", 1)
    for key, leaf in zip(TARGETS, names):
        term = key + ARGS.get(leaf, "")
        spec = spec.replace("  sorry\n", f"  exact {term}\n", 1)
    require(not re.search(r"\b(sorry|admit|axiom)\b", spec), "Unresolved placeholder")
    return spec + "\n" + "".join(f"#print axioms {name}\n" for name in restated())


def run(direct=False):
    print(check_version(direct))
    result = run_lean_text(independent_target(), direct)
    names = restated()
    rows = verify_axioms(result, names)
    for claim, name in zip(TARGETS, names):
        print(f"Lean accepted {claim} with {', '.join(sorted(rows[name])) or '(none)'}")
    print(f"Matched {len(TARGETS)} statements from the independent specification.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--direct", action="store_true", help="Use an already built LEAN_PATH.")
    run(p.parse_args().direct)
