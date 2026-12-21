"""Read the actual axiom dependencies of all manuscript declarations and the comparison targets."""

import argparse
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _project import (
    LEAN,
    TARGETS,
    axiom_map,
    check_version,
    audited_names,
    read,
    require,
    run_lean_text,
    verify_axioms,
)


def run(direct=False):
    print(check_version(direct))
    names = audited_names()
    source = "import Solution\n" + "".join(f"#print axioms {n}\n" for n in names)
    rows = verify_axioms(run_lean_text(source, direct), names)
    baseline = axiom_map(read(LEAN / "Verification.txt"))
    require(
        all(baseline.get(n) == rows[n] for n in names),
        "Axiom report differs from Verification.txt",
    )
    for name in names:
        print(f"{name}\t{', '.join(sorted(rows[name])) or '(none)'}")
    counts = Counter(len(rows[n]) for n in names)
    print(
        f"{len(names)} declarations including {len(TARGETS)} targets. Axioms per declaration: {dict(sorted(counts.items()))}"
    )
    print("All recorded axiom sets match, including the comparison targets.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--direct", action="store_true", help="Use an already built LEAN_PATH."
    )
    run(p.parse_args().direct)
