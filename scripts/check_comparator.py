"""Type-check the independent target against Solution in Lean.

This local check does not run the Palomar Comparator or its external kernels.
The archived Palomar verification and its exact scope are documented separately.
"""

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _project import (
    ALLOWED,
    LEAN,
    TARGET,
    check_version,
    config,
    proof_graph,
    read,
    require,
    run_lean_text,
    verify_axioms,
)


def independent_target():
    cfg = config()
    require(
        cfg["challenge_module"] == "Challenge"
        and cfg["solution_module"] == "Solution"
        and cfg["theorem_names"] == [TARGET]
        and cfg["definition_names"] == []
        and set(cfg["permitted_axioms"]) == ALLOWED,
        "Review the changed comparator target",
    )
    proof_graph()
    spec = read(LEAN / "Challenge.lean")
    require(
        spec.startswith("module\n") and spec.count("  sorry\n") == 1,
        "Unexpected specification",
    )
    require(
        "import Solution" not in spec and "import Paper" not in spec,
        "The original statement must be independent",
    )
    # Preserve the statement and all three definitions. Give them fresh names
    # so Lean checks the imported proof against their definitional content.
    spec = spec.replace("A279609Registry", "A279609Readback")
    spec = spec.replace("module\n", "module\npublic import Solution\n", 1)
    spec = spec.replace("  sorry\n", f"  exact {TARGET}\n")
    require(
        not re.search(r"\b(sorry|admit|axiom)\b", spec), "Unresolved proof placeholder"
    )
    return spec + "\n#print axioms A279609Readback.criteria\n"


def run(direct=False):
    print(check_version(direct))
    name = "A279609Readback.criteria"
    output = run_lean_text(independent_target(), direct)
    rows = verify_axioms(output, [name])
    print(
        f"Lean accepted {TARGET} at the independently restated type of Challenge.criteria."
    )
    print(f"{name} uses {', '.join(sorted(rows[name]))}")
    print("Scope: all three equivalences in Theorem 1. Local Lean check only.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--direct", action="store_true", help="Use an already built LEAN_PATH."
    )
    run(p.parse_args().direct)
