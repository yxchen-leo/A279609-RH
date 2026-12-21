# Verification records

The v1.1.0 release includes the [manuscript](../output/A279609.pdf) and a copy of [A279609-source.zip](../output/A279609-source.zip) named `paper-source.zip`. The [manifest](manifest.json) records the hashes, Lean toolchain, Mathlib revision and thirteen comparison targets. It excludes itself. See the [reproduction guide](../docs/reproducibility.md) to repeat the checks.

| Record | Scope |
| --- | --- |
| [lean.log](lean.log) | Kernel replay of all 197 modules in the proof, with no project module in the imported base. The independent specification compiles separately. |
| [axioms.log](axioms.log) | 147 declarations in the [index](../docs/statement-index.yaml), including the 13 targets. |
| [comparator.log](comparator.log) | Local Lean comparisons with thirteen independently restated types, including the non-strict H3 criterion and the position of the first scaled decrease. |
| [computations.log](computations.log) | Prime multipliers, integer comparisons, extended proof data, 25 floors, the dated 22-row comparison and Figure 1. |
| [positions.log](positions.log) | Five further checks relating the proved integer lists to the computations and the historical table. The generated module is replayed separately. |
| [pdf.log](pdf.log) | Page dimensions and measured margins of the distributed PDF. |

For the group replay, the project objects were compiled from source against cached dependencies before running the replay driver with `--direct`. [GroupReplay.lean](../scripts/GroupReplay.lean) loads the external imports once, checks for overlap and then replays the project in dependency order. Lean's replay checks safe, non-partial declarations. The Lean runtime and external imports form the trusted base. The local check of the independent statement does not run the remote registry. [Palomar's own record](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) describes its registered version and verification scope.

The [axiom report](../lean/Verification.txt) includes 83 names from [Paper.lean](../lean/Paper.lean), 35 entries from the indexing and interval proofs, 16 entries from [Scaled.lean](../lean/Scaled.lean) and the 13 targets in [Solution.lean](../lean/Solution.lean). The allowed axioms are `Classical.choice`, `Quot.sound` and `propext`. The [numbering table](../docs/theorem-map.md) links the paper to these proofs.

## Files preserved for previous editions

- [verify.py](verify.py) is the standalone executable from Appendix A. [integer-check.txt](integer-check.txt) is its expected output.
- [check.py](check.py) and [compare.py](compare.py) forward earlier commands to the current calculation scripts.
- [figure.py](figure.py) generates the earlier external figure using ReportLab. The [current diagram](../paper/figures/support.tex) is included directly in the submission source.
