# Revision history

The [manuscript](paper/main.tex) on `main` is the source for the [PDF](output/A279609.pdf) and [submission archive](output/A279609-source.zip). GitHub dates refer to releases. Hexagon dates refer to manuscript revisions. [Hexagon](https://hexagonmath.org/2612.01228) lists the public versions.

## Repository revision v1.1.2 · 24 December 2026

[Section 8](paper/sections/08-formalization.tex) specifies the quantifiers in the first equivalence and explains why the thirteen comparison targets need no historical observations. The Lean-only archive retains the queue proof and the figure contact proofs. The manuscript, independent arithmetic checks and dated table remain available here with their separate [reuse terms](NOTICE.md). The proof sources and the thirteen statements are unchanged from the preceding main revision.

The [22 December manuscript on Hexagon](https://hexagonmath.org/2612.01228v7) remains available as v7. The published [Palomar v1 entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) records one declaration.

## GitHub release v1.1.1 · 22 December 2026

[Proposition 6.2](paper/sections/06-finite.tex) proves correctness of an [executable priority queue](lean/QueueRun.lean). The [Lean proof](docs/priority-queue.md) covers all 6,664 selections, the exact product and divisor sum at every step, and the final cutoff. A separate [execution check](verification/queue.log) compares the Lean and Python programs with the recorded multipliers.

For Figure 1, [only 12 and 60 lie on the line](lean/FigureSupport.lean) among integers at least 2. [All 22 signed differences](lean/HistoricalRows.lean) from a dated OEIS table are proved for fixed integers. The [source and digest checks](computations/README.md) separate provenance from the mathematics.

The [17-page paper](output/A279609.pdf) and [expanded source](output/A279609-source.zip) include these changes. The [proof index](docs/statement-index.yaml) maps 14 numbered results and 17 equations, with 176 declarations audited across a proof graph of 205 modules. The 13 independent targets are unchanged. The earlier Palomar and Hexagon records still refer to their original revisions. RH and the unscaled monotonicity question remain open.

## GitHub release v1.1.0 · 21 December 2026

[Theorem 7.1](paper/sections/07-intervals.tex) answers Smith’s second question. The first decrease after division by powers of two occurs between positions 24 and 25. The paper gives 25 exact floors. [Scaled.lean](lean/Scaled.lean) proves the first failure and every earlier comparison. The [independent calculation](computations/scaled.py) uses integer and rational arithmetic.

Corollaries 1.2 and 3.3 identify two further criteria for RH. One is nonnegativity of all the terms, the other is the non-strict Robin condition in the catalogue reduction. The [proof guide](docs/proof-outline.md) distinguishes all three sequences being compared. RH and the unscaled conjecture remain open.

The indexing and arithmetic proofs now belong to the Lean project. The [independent specification](lean/Challenge.lean) has 13 comparison targets. The [manuscript index](docs/statement-index.yaml) maps all 13 numbered results and 17 equations to proofs, including the two-endpoint estimate in Proposition 5.2. [Registry metadata](formalization.yaml) now lives at the repository root. The existing Palomar v1 record covers the earlier conjunction at its original commit. The [archived 4.33.1 sources](https://github.com/yxchen-leo/A279609-RH/tree/684a7afcbaf3cdcb6c90878c0b9fcc74439cb873) remain available.

## GitHub release v1.0.2 · 19 December 2026

The [Lean replay driver](scripts/GroupReplay.lean) now uses the module system. The [comparison script](scripts/check_comparator.py) reports the registered theorem by name and identifies Theorem 1.1 by its current and original numbers. The Lean workflow checks changes to the verification scripts on pushes to `main`. The [reproduction guide](docs/reproducibility.md) includes an alternative temporary directory for Windows.

The English and Chinese guides focus on Lean 4.35.0 and distinguish the [three registered equivalences](lean/PORTING.md) from the [supplementary checks of the first 22 terms](computations/README.md). The [earlier Lean 4.33.1 development](https://github.com/yxchen-leo/A279609-RH/tree/684a7afcbaf3cdcb6c90878c0b9fcc74439cb873) is preserved at its original commit. The [credits](docs/contributions.md) link each contribution separately.

The manuscript, mathematical proof sources, pinned dependencies and two manuscript attachments are unchanged from v1.0.1. The Palomar record remains at v1.

## GitHub release v1.0.1 · 18 December 2026

The Lean documentation and project metadata now distinguish the original numbering from the current [numbering](docs/theorem-map.md), record the partial author check described in [Section 8](paper/sections/08-formalization.tex) and identify the [rights for each edition](NOTICE.md). The manuscript, Lean proof sources, computations and the archived Palomar submission are unchanged.

## GitHub release v1.0.0 · 18 December 2026

This first GitHub release pairs the manuscript of 18 December with its Lean 4.35.0 project. Its numbering is independent of the Hexagon versions and the Palomar record.

## 18 December 2026 · [Hexagon v6](https://hexagonmath.org/2612.01228v6) · Section numbering, review disclosure and license

- The manuscript now uses the 11-point AMS article class on US Letter paper. The running heads and page numbers fit inside one-inch margins. The [theorem map](docs/theorem-map.md) pairs the new section-based numbers with the earlier continuous numbers.
- Section 8 records that Chen Yanxi has checked and understood part of the manuscript. The mathematical statements, proofs, appendix program and Lean files are unchanged.
- Chen Yanxi reserves the rights to this edition of the manuscript, its TeX sources and PDF. The [notice](NOTICE.md) specifies the scope of Apache-2.0 for software and preserves all earlier CC BY 4.0 grants.

## 15 December 2026 · [Hexagon v5](https://hexagonmath.org/2612.01228v5) · Table note and reproducibility

- Section 1 specifies the order of the colossally abundant inputs. Positions 14–22 of the [OEIS table](https://oeis.org/A279609/b279609.txt) consulted on this date are smaller than the values from the definition. At position 14, the formula gives 81,053,642 and the table gives 81,053,635. The theorem has always concerned the formula. See the [22 calculations](computations/data/positions.csv).
- The paper now occupies 13 A4 pages with at least one inch of visible margin. The appendix prints the same program in three blocks. The diagram and bibliography are included in the expanded TeX source. This resolves a missing external figure dependency in the previous source archive.
- Section 8 clarifies the endpoint assumptions in the proof of (12). The numbered results, their proofs and the existing Lean project are unchanged. A [separate Lean check](lean/OEISAudit.lean) verifies the first 22 formula values.
- Added a [theorem index](docs/theorem-map.md), [verification guide](docs/reproducibility.md), [checks and logs](verification/), and workflows. The old PDF and appendix program URLs remain valid.

## 14 December 2026 · [Hexagon v4](https://hexagonmath.org/2612.01228v4)

Section 8 links to the repository, the Lean project and the executable appendix on `main`. The mathematical results were unchanged.

## 13 December 2026 · [Hexagon v3](https://hexagonmath.org/2612.01228v3)

Updated the references to the Lean 4.35.0 development and the executable appendix. The [Lean 4.33.1 project](https://github.com/yxchen-leo/A279609-RH/tree/684a7afcbaf3cdcb6c90878c0b9fcc74439cb873) remains available separately.

## 12 December 2026 · [Hexagon v2](https://hexagonmath.org/2612.01228v2)

Section 8 documents the Lean proofs of Proposition 5, (12) and all parts of Lemma 10, including the exact count and the decrease from 6 to 12.

## 11 December 2026 · [Hexagon v1](https://hexagonmath.org/2612.01228v1)

First preprint with the equivalences of Theorem 1, one figure, the finite computation and an account of the Lean proof.
