# Verification records

The v1.1.1 release includes the [manuscript](../output/A279609.pdf) and a copy of [A279609-source.zip](../output/A279609-source.zip) named `paper-source.zip`. The [manifest](manifest.json) records the hashes, Lean toolchain, Mathlib revision and thirteen comparison targets. It excludes itself. See the [reproduction guide](../docs/reproducibility.md) to repeat the checks.

| Record | Scope |
| --- | --- |
| [lean.log](lean.log) | Kernel replay of all 205 modules in the proof, with no project module in the imported base. The independent specification compiles separately. |
| [axioms.log](axioms.log) | 176 declarations in the [index](../docs/statement-index.yaml), including the 13 targets. |
| [comparator.log](comparator.log) | Local Lean comparisons with thirteen independently restated types, including the non-strict H3 criterion and the position of the first scaled decrease. |
| [computations.log](computations.log) | Prime multipliers, independent sorting, all 13,206 rate intervals and the cutoff, integer comparisons, extended proof data, 25 floors, the dated 22-row comparison and Figure 1. |
| [positions.log](positions.log) | Seven further checks relating the proved integer lists to the computations and the historical table. The generated module is replayed separately. |
| [queue.log](queue.log) | The executable Lean and Python queues agree on all 6,664 selections and the least gap. The comparison also checks the terminal product, divisor sum and multiplier bytes. The [dependency audit](../scripts/CheckDependencies.lean) tracks uses of the recorded trace and historical lists. |
| [pdf.log](pdf.log) | Page dimensions and measured margins of the distributed PDF. |

For the group replay, the project objects were compiled from source into an empty project directory against the pinned dependency cache before running the replay driver with `--direct`. [GroupReplay.lean](../scripts/GroupReplay.lean) loads the external imports once, checks for overlap and then replays the project in dependency order. Lean's replay checks safe, non-partial declarations. The Lean runtime and external imports form the trusted base. The local check of the independent statement does not run the remote registry. [Palomar's own record](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) describes its registered version and verification scope.

The [axiom report](../lean/Verification.txt) includes 83 names from [Paper.lean](../lean/Paper.lean), 35 entries from the indexing and interval proofs, 16 entries from [Scaled.lean](../lean/Scaled.lean), 3 on [Figure 1](../lean/FigureSupport.lean), 1 on the [22 fixed values](../lean/HistoricalRows.lean), 25 on the [priority queue](../docs/priority-queue.md) and the 13 targets in [Solution.lean](../lean/Solution.lean). The allowed axioms are `Classical.choice`, `Quot.sound` and `propext`. The [numbering table](../docs/theorem-map.md) links the paper to these proofs.

The [historical data check](../scripts/check_snapshot.py) reconstructs the original b-file and verifies its digest offline. Optional arguments compare the bytes with archived downloads and a pinned OEIS sequence entry. Website history, rendering, the Python implementation and file hashes are external evidence. The [proof guide](../docs/priority-queue.md) describes exactly what the Lean queue theorem covers.

## Files preserved for previous editions

- [verify.py](verify.py) is the standalone executable from Appendix A. [integer-check.txt](integer-check.txt) is its expected output.
- [check.py](check.py) and [compare.py](compare.py) forward earlier commands to the current calculation scripts.
- [figure.py](figure.py) generates the earlier external figure using ReportLab. The [current diagram](../paper/figures/support.tex) is included directly in the submission source.
