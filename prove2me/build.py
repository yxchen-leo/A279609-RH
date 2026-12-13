"""Reconstruct the accepted Prove2.me solution without network access."""

import argparse
from hashlib import sha256
from pathlib import Path


HERE = Path(__file__).resolve().parent
LEAN = HERE.parent / "lean"
EXPECTED = "5451d982c633af5a4d8aa486e415dc53b6b466fa3792e84c921fc5c8d797f0f0"
PREAMBLE = """import Mathlib
import Theorems.Thm_LeanEval_NumberTheory_lagarias_harmonic_upper_bound
import Theorems.Thm_LeanEval_NumberTheory_lagarias_robin_upper_bound
import Theorems.Thm_LeanEval_NumberTheory_lagarias_robin_oscillation

/-
The Riemann hypothesis and OEIS A279609. Chen Yanxi, Apache-2.0.
https://github.com/yxchen-leo/A279609-RH/tree/73d4a7aa3ce18e2d4f246a3053d3c1aeaf73880f
The statement of monotonicity follows rantech-za at Left to Solve.
The finite verification, support and growth arguments follow yxchen-leo,
https://github.com/lefttosolve2/open-math-agents/pull/227278.
The three analytic estimates are the LeanEval.NumberTheory results imported above.
-/
"""
APPLICATION = """ := by
  simp only [Int.floor_sub_natCast]
  exact A279609Port.criteriaFromEstimates
    LeanEval.NumberTheory.lagarias_robin_upper_bound
    LeanEval.NumberTheory.lagarias_harmonic_upper_bound
    LeanEval.NumberTheory.lagarias_robin_oscillation
"""


def section(filename: Path, start: str, end: str = "") -> str:
    text = filename.read_text(encoding="utf-8")
    if text.count(start) != 1 or (end and text.count(end) != 1):
        raise ValueError(f"Unexpected module layout in {filename.name}")
    text = text[text.index(start):]
    return text[:text.index(end)] if end else text


def assemble() -> bytes:
    # Keep every integer witness in the checked prefix. The platform proof
    # uses the weak Robin estimate in place of the strict corollary.
    forward = section(LEAN / "A279609.lean", "\nnamespace OMA.S_oeis_a279609\n",
                      "\nnamespace A279609FromRobin\n") + "\n"
    reverse = section(LEAN / "ReverseCore.lean", "import A279609\n").removeprefix(
        "import A279609\n")
    bound = section(LEAN / "ReverseBound.lean", "import ReverseCore\n").removeprefix(
        "import ReverseCore\n")
    bridge = section(HERE / "Bridge.lean", "\nnamespace A279609Port\n",
                     "\n#print axioms").strip()
    statement = section(HERE / "Statement.lean", "theorem A279609Port.original :\n",
                        " := by\n").replace("A279609Port.original", "solution", 1)
    parts = [PREAMBLE.rstrip(), (forward + reverse + bound).strip(), bridge,
             statement + APPLICATION]
    result = "\n\n".join(parts).encode("utf-8")
    if sha256(result).hexdigest() != EXPECTED:
        raise ValueError("Reconstructed file differs from the accepted proof")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write a new solution.lean file")
    args = parser.parse_args()
    result = assemble()
    print(f"SHA-256 {EXPECTED}  ({len(result)} bytes)")
    if args.output:
        with args.output.open("xb") as out:
            out.write(result)


if __name__ == "__main__":
    main()
