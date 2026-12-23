# The Riemann hypothesis and the Lagarias difference on colossally abundant numbers

Chen Yanxi · [Manuscript, 24 December 2026](https://github.com/yxchen-leo/A279609-RH/blob/3d02388e5425b7304b047733e0febdd7c00f11d2/output/A279609.pdf) · [Hexagon v7](https://hexagonmath.org/2612.01228v7) · [Full repository](https://github.com/yxchen-leo/A279609-RH/tree/3d02388e5425b7304b047733e0febdd7c00f11d2) · [Provenance](NOTICE.md)

## Mathematical scope

For every colossally abundant integer $n$, let $D(n)$ be the Lagarias difference and $F(n)$ its integer floor. The first equivalence in `A279609Registry.criteria` compares $F(m)$ and $F(n)$ for every colossally abundant pair $m<n$, including tied maximizers. It identifies that nondecrease conjecture with Mathlib's Riemann hypothesis. The other two equivalences allow eventual nondecrease or a uniform real lower bound on the gap. RH itself remains open.

The [independent specification](lean/Challenge.lean) gives thirteen statements. The [proofs](lean/Solution.lean) and [scope map](formalization.yaml) also cover indexing, nonnegativity, the Robin condition, excursions, the quantitative estimate and the finite exception. For the stronger scaled question the first drop occurs from position 24 to 25, or from Lean index 23 to 24 with no terms omitted. The [original Palomar entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) covers the single conjunction `criteria`.

[QueueCorrect.lean](lean/QueueCorrect.lean) proves correctness of the Lean priority queue for the 6,664 selections. [FigureSupport.lean](lean/FigureSupport.lean) proves the two contacts. These are supporting results outside the thirteen comparison targets. The [full checks](https://github.com/yxchen-leo/A279609-RH/blob/3d02388e5425b7304b047733e0febdd7c00f11d2/docs/reproducibility.md) also compare both implementations and verify a dated table. This tree omits the table, its comparison module, the manuscript and the external tests. None of the thirteen proofs uses the observed values.

## Reproduction

In `lean/`, use the pinned Lean 4.35.0 toolchain, run `lake exe cache get`, then `lake build`. The [configuration](lean/comparator.json) lists the thirteen targets. Only the specification admits a placeholder per statement. The 204 local modules leading to `Solution` exclude `Challenge`. The [checksums](lean/SHA256SUMS) cover the build inputs and the copy of the Apache license.

[Porting notes](lean/PORTING.md) document the imported sources. OpenAI Codex assisted with the development, including `gpt-6.3-astra` in the December 21, 22 and 24 revisions. Chen Yanxi reports having checked and understood part of the paper. The remaining parts have not undergone human mathematical verification.
