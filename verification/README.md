# Verification records

GitHub release v1.0.2 retains the manuscript, Lean proof sources and computations of v1.0.1. Its TeX attachment is a copy of [A279609-source.zip](../output/A279609-source.zip) under the name `paper-source.zip`. The updated digests cover the documentation, replay driver, verification scripts, workflow and metadata.

The 19 December 2026 checks reran the Lean replay, axiom audit, statement comparison, supplementary proofs, numerical calculations and PDF builds. The logs below record the results for this release. The original [Lean build report](../lean/Verification.txt) covers the same mathematical sources. The [numbering table](../docs/theorem-map.md) connects the editions. [manifest.json](manifest.json) records SHA-256 hashes, the Lean toolchain, the Mathlib revision and the comparison target. The manifest excludes itself. See the [reproduction guide](../docs/reproducibility.md) to run the checks.

| Record | Scope |
| --- | --- |
| [lean.log](lean.log) | Group replay of the 190 local modules needed by `Solution`, with no project module in the imported base. The independent `Challenge` was compiled separately. |
| [axioms.log](axioms.log) | Lean's axiom sets for the 83 declarations selected in [Paper.lean](../lean/Paper.lean) and the additional registry target. |
| [comparator.log](comparator.log) | Local Lean type check of the three equivalences in Theorem 1.1 (formerly Theorem 1) against the independent statement. |
| [computations.log](computations.log) | Integer comparisons, prime multipliers, extended proof data, the first 22 formula values and Figure 1. |
| [positions.log](positions.log) | Axiom checks of 38 supplementary declarations and replay of the six table proof modules plus the generated CSV comparison. |
| [pdf.log](pdf.log) | Page dimensions, measured margins and source package checks. |

For the group replay, the project objects were compiled from source against cached dependencies before running the replay driver with `--direct`. [GroupReplay.lean](../scripts/GroupReplay.lean) loads the external imports once, checks for overlap and then replays the project in dependency order. Lean's replay checks safe, non-partial declarations. The Lean runtime and external imports form the trusted base. The local check of the independent statement does not run the remote registry. [Palomar's own record](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) describes its registered version and verification scope.

In the 83-declaration audit, 79 entries use the three standard axioms `Classical.choice`, `Quot.sound` and `propext`. One uses `propext` alone and three use none. The registry theorem uses those three standard axioms. The full original type and dependency listing is [Verification.txt](../lean/Verification.txt).

## Files preserved for previous editions

- [verify.py](verify.py) is the standalone executable from Appendix A. [integer-check.txt](integer-check.txt) is its expected output.
- [check.py](check.py) and [compare.py](compare.py) forward earlier commands to the current calculation scripts.
- [figure.py](figure.py) generates the earlier external figure using ReportLab. The [current diagram](../paper/figures/support.tex) is included directly in the submission source.
