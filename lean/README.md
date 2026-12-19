# Lean proof of the A279609 equivalences

This project uses [Lean 4.35.0](lean-toolchain) and the dependencies pinned in [lake-manifest.json](lake-manifest.json). It includes the required parts of [Robin1984](Robin1984/) and [PrimeNumberTheoremAnd](PrimeNumberTheoremAnd/). The [porting notes](PORTING.md) describe their provenance. Historical comments in the sources may refer to earlier toolchains.

## Reading the proof

1. [Paper.lean](Paper.lean) follows the manuscript and checks 83 declarations. Its main result is `A279609Paper.main`. See the [theorem map](../docs/theorem-map.md).
2. [Equivalence.lean](Equivalence.lean) also assembles the three equivalences. Both proofs use Mathlib's `RiemannHypothesis`.
3. [Challenge.lean](Challenge.lean) states the target using Mathlib. Its single `sorry` marks the independent specification. [Solution.lean](Solution.lean) imports the proof and translates the floor expression. Its import graph excludes `Challenge`.
4. [comparator.json](comparator.json) and [formalization.yaml](formalization.yaml) describe the registry target. The [repository index](../formalization.yaml) separately maps the paper to the proofs.

## Running the checks

Install [Elan](https://github.com/leanprover/elan) and Python 3.10 or later. From the repository root, optionally fetch the Mathlib cache and then run the proof checks.

```sh
(cd lean && lake exe cache get)
python -I scripts/verify_all.py --lean-only
```

The parenthesized command is for a POSIX shell. In PowerShell, enter `lean`, run `lake exe cache get` and return to the root. The main command builds the two Lake targets, replays the 190 modules leading to `Solution`, reads the axiom dependencies and checks the theorem against a fresh copy of the specification. It also runs the [supplementary checks of the first 22 terms](../computations/README.md) in a temporary directory. See [verification records](../verification/) for the scope of the replay.

For manual Lake commands, the original per-module replay of the 29 manuscript modules, and the initial verification output, see [README.txt](README.txt) and [Verification.txt](Verification.txt). The [numbering table](../docs/theorem-map.md) matches the earlier labels in the manual and source comments to those used in the current manuscript.

The [archived Lean 4.33.1 project](https://github.com/yxchen-leo/A279609-RH/tree/684a7afcbaf3cdcb6c90878c0b9fcc74439cb873) is self-contained. Use separate Lake build directories for the two toolchains.
