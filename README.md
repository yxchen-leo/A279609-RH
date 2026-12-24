# OEIS A279609 and the Riemann hypothesis

**Chen Yanxi** · [Read the paper](output/A279609.pdf) · [Lean proof](lean/Paper.lean) · [Hexagon v7](https://hexagonmath.org/2612.01228v7) · [Palomar v2](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=2) · [Releases](https://github.com/yxchen-leo/A279609-RH/releases) · [中文说明](README.zh-CN.md)

Does the sequence in [OEIS A279609](https://oeis.org/A279609) ever decrease? It never decreases if and only if the Riemann hypothesis holds. Gene Ward Smith also asked about the sequence obtained by dividing the term at position $j$ by $2^j$. **That sequence first decreases from position 24 to 25.** The unscaled term increases across this step. The ordinary conjecture and the Riemann hypothesis remain open.

This repository revision (v1.1.2, 24 December 2026) includes the [17-page manuscript](output/A279609.pdf), [modular source](paper/), [standalone TeX archive](output/A279609-source.zip) and Lean 4.35.0 proofs. [GitHub v1.1.1](https://github.com/yxchen-leo/A279609-RH/releases/tag/v1.1.1) and [Hexagon v7](https://hexagonmath.org/2612.01228v7) contain the 22 December manuscript, including the [proof of priority queue correctness](docs/priority-queue.md) for the first 6,664 colossally abundant numbers.

| Goal | Start here |
| --- | --- |
| Understand the argument | [Proof outline](docs/proof-outline.md) · [Numbered results and Lean proofs](docs/theorem-map.md) |
| Follow the verified enumeration | [Queue algorithm](lean/QueueRun.lean) · [Correctness proof](lean/QueueCorrect.lean#L158) · [Comparison with Python](verification/queue.log) |
| Inspect the formalization | [Lean project](lean/README.md) · [Declaration index](docs/statement-index.yaml) · [Registry metadata](formalization.yaml) · [Independent statement](lean/Challenge.lean) |
| Reproduce the checks | [Instructions](docs/reproducibility.md) · [Computations](computations/) · [Verification records](verification/) |
| Cite or reuse the work | [BibTeX](citation.bib) · [Citation metadata](CITATION.cff) · [Revision history](HISTORY.md) · [Credits and AI use](docs/contributions.md) |

Use [Paper.lean](lean/Paper.lean) for Theorem 1.1 and [Scaled.lean](lean/Scaled.lean) for the counterexample and the two further criteria for RH. Each of the [thirteen comparison targets](lean/Challenge.lean) has a [proof](lean/Solution.lean).

The first six terms are `0, 0, 0, 2, 6, 34`. The real difference drops from about 0.83 at 6 to about 0.32 at 12, while both floors are zero. This happens before scaling and concerns a different pair.

Position 1 corresponds to the input 2. The [OEIS table](https://oeis.org/A279609/b279609.txt) rechecked on 21 December 2026 labels that term 2. Its values at positions 14–22 are smaller than the floors defined by the formula. At position 14 the input is 367,567,200 and the floor is 81,053,642, compared with 81,053,635 in the table. [Lean derives the floors](lean/OEISAudit.lean) from the formula and [proves all 22 signed differences](lean/HistoricalRows.lean#L36) for the fixed data. The [reproduction guide](computations/README.md) links the [22 calculations](computations/data/positions.csv) to a versioned source.

## The result

For each positive integer $n$, define the harmonic number $H_n = \sum_{k=1}^{n} 1/k$. Let $\sigma(n)$ be the sum of the positive divisors of $n$. Write

$$
D(n)=H_n+e^{H_n}\log H_n-\sigma(n),\qquad F(n)=\lfloor D(n)\rfloor.
$$

An integer $n\gt 1$ is *colossally abundant* if, for some $\varepsilon\gt 0$, it maximizes $\sigma(k)/k^{1+\varepsilon}$ over all integers $k\gt 1$. Include all ties and list the maximizers in increasing order.

**Theorem 1.1.** The following four statements are equivalent.

1. The Riemann hypothesis holds.
2. $F$ is nondecreasing on the colossally abundant numbers.
3. $F$ is eventually nondecreasing on those numbers.
4. $D$ is bounded below on those numbers.

The equivalence leaves the truth of the Riemann hypothesis open. The Lean proof uses Mathlib's `RiemannHypothesis` and the [Left to Solve problem statement](https://lefttosolve.com/p/oeis-a279609/). The main equivalence in `A279609Equivalence` is

```lean
theorem rh_iff_monotonicity :
    RiemannHypothesis ↔ OMA.S_oeis_a279609.Monotonicity
```

**Corollaries 1.2 and 3.3.** Two more conditions are each equivalent to RH. One is nonnegativity of every term. The other is the non-strict Robin inequality $\sigma(k)/k\le e^\gamma\log\log k$ for **every** integer $k\gt5040$. This second condition is H3 in the [Left to Solve reduction](https://github.com/lefttosolve2/open-math-agents/pull/227278). The equivalence explains why the reduction still leaves an open problem.

## The first scaled decrease

Write $c_1=2,c_2=6,\ldots$ for the increasing list and $a_j=F(c_j)$. The sequence $a_j/2^j$ is nondecreasing at a step exactly when $a_{j+1}\ge 2a_j$. [Theorem 7.1](paper/sections/07-intervals.tex) proves this for $1\le j\le 23$ and finds the first failure.

| Position | Input | Floor |
|---:|---:|---:|
| 23 | 9200527969062830400 | 1712740195139495761 |
| 24 | 395622702669701707200 | 70751447496390094448 |
| 25 | 791245405339403414400 | 140784258857100994253 |

We have $a_{25}\gt a_{24}$ and $2a_{24}-a_{25}=718636135679194643$. The [Lean argument](lean/Scaled.lean) proves the positions, exact values and minimality. [Independent integer arithmetic](computations/scaled.py) reproduces the 25 floors. Lean index 23 is position 24. Starting the denominator at a different power of two preserves all comparisons. With the b-file’s numbering this pair would carry labels 25 and 26, beyond the 22 rows in the dated file.

## Proof guide

| Proof component | Where to look |
| --- | --- |
| Full proof in manuscript order and statement checks | [`A279609Paper.main`](lean/Paper.lean) |
| Background results and the Lagarias criterion | [Divisor bounds, unboundedness and the criterion](lean/Background.lean), [strict inequalities up to 5,040](lean/LagariasFinite.lean) |
| Lemmas 2.1, 2.2 and 3.1, Corollary 4.2 and Lemma 5.1 | [Common support, transfer, harmonic and derivative bounds](lean/PaperLemmas.lean), [calculus and prime estimates](lean/Details.lean) |
| Equations (3.1) and (3.2) | [Robin and oscillation](lean/RobinProof.lean), [initial range](lean/Startup.lean), [finite CA comparisons](lean/RobinRows.lean) |
| Power layers, ties and Lemma 4.1 | [Layer decomposition](lean/Layers.lean), [large prime power](lean/A279609.lean) |
| Lemma 6.1 and the unique drop in the real difference | [`lemma10` and `unique_drop`](lean/Finite.lean), [exhaustion](lean/Enumeration.lean), [endpoint and first terms](lean/Numbers.lean) |
| Figure 1 and its two points of contact | [Only 12 and 60 attain the maximum, among all integers at least 2](lean/FigureSupport.lean#L25) |
| Proposition 6.2 | [Queue invariant](lean/QueueInvariant.lean), [bounds and soundness](lean/QueueRates.lean), [finite tests](lean/QueueOrder.lean), [execution and correctness](lean/QueueCorrect.lean) |
| Ordering, cutoff and all maximizers at each crossing | [Cutoff](lean/Cutoff.lean), [supporting parameters](lean/SupportPath.lean) |
| Series, rounding and numerical table | [Remainders](lean/Intervals.lean), [directed rounding](lean/Rounding.lean), [prime count](lean/PrimeCount.lean), [integer table](lean/NumericalTable.lean) |
| All three equivalences | [`A279609Equivalence.main`](lean/Equivalence.lean) |
| Monotonicity implies RH | [`rh_of_monotonicity`](lean/Reverse.lean), [transfer from CA numbers](lean/ReverseCore.lean), [shifted logarithm](lean/ReverseBound.lean), [endpoint bounds](lean/ReverseEndpoints.lean) |
| RH implies monotonicity | [Analytic and finite ranges](lean/ForwardCore.lean), [extended certificate](lean/Extended.lean) |
| Proposition 3.2, negative excursions if RH fails | [`A279609Converse.proposition5`](lean/Oscillation.lean) |
| Proposition 5.2 and (5.3), growth from two endpoint bounds | [`growth_of_endpoints`](lean/Growth.lean) |
| Corollaries 1.2 and 3.3 and Theorem 7.1 | [Indexing](lean/Indexed.lean), [earlier values](lean/OEISAudit.lean), [scaled comparison and criteria](lean/Scaled.lean) |
| Original definitions, finite prefix, support and derivative estimates | [`A279609.lean`](lean/A279609.lean) |

## The finite lemma

[Lemma 6.1](lean/Finite.lean) counts the CA numbers themselves. There are 6,664 in the closed interval from 2 through the certified endpoint $v$. Every later CA number is a multiple of $v$. Of the 6,663 consecutive comparisons, 6,662 give strict growth before taking floors. The one decrease from 6 to 12 leaves the floor unchanged. Under RH the same pair is the only decrease on the entire sequence.

[Proposition 6.2](paper/sections/06-finite.tex) explains why the queue reaches exactly this endpoint. A successful run always takes the unique greatest next rate among **all** primes. The proof also shows success for the stated precision and cutoff. With a limit below 6,664 selections the program runs out of steps. At any sufficient limit it returns the same factors, terminal product, divisor sum and minimum separation. Every prefix has its correct rank and divisor sum. See the [proof guide](docs/priority-queue.md).

The [interval calculation](lean/NumericalTable.lean) checks the reported integer margins in fourteen blocks after the first three products. Both minima occur at the last selection. The proof of Lemma 6.1 uses a separate certificate of strict growth. Neither mathematical proof depends on running Python.

## Quantitative bounds

**Proposition 3.2.** If RH fails, there are constants $b\gt 0$ and $0 \lt \beta \lt 1/2$ for which infinitely many colossally abundant numbers satisfy

$$
D(n) \lt -b\frac{n\log\log n}{(\log n)^\beta}.
$$

The [independent oscillation proof](lean/Oscillation.lean) takes $b=1$. The [transfer argument](lean/Analytic.lean) uses the exponent from (3.2) and takes $b=c/4$. Section 8 explains the logical dependencies.

**Equation (5.3).** Let $m \lt n$ be consecutive colossally abundant numbers with $\log m\ge 100$ and $\log n\ge 65536$. Robin's bound at the two endpoints suffices for

$$
D(n)-D(m) \gt \frac{e^\gamma(n-m)}{100\log n}.
$$

Here $\gamma$ is Euler's constant. The [axiom audit](lean/Verification.txt) reports only `propext`, `Classical.choice` and `Quot.sound` for Theorem 1.1 and both quantitative results.

## Reproduce the results

From the repository root, use Python 3.10 or later with the standard library. The checker uses Git to list tracked Lean files in a checkout. An unpacked source archive needs no Git installation.

```sh
python -I scripts/verify_all.py --quick
```

In revisions after v1.1.1, this command also checks module headers and line counts across the repository, including standalone Lean drivers under `scripts/`. The full Lean check also parses the headers with the pinned compiler. Run `python -I scripts/test_sources.py` for the regression tests.

The quick check verifies file digests, the 25 printed floors and the dated 22-row comparison, compares the program in Appendix A with [verify.py](verification/verify.py), and checks all 6,663 prime multipliers against the Lean data. It also regenerates [Extended.lean](lean/Extended.lean) in a temporary directory. The extension adds 857 transitions, making 7,520 in total from 2, to reach the analytic threshold $\log n \ge 74500$. The quick check reads the saved Lean logs without invoking Lean. The [heap-free check](computations/order.py) reconstructs the order by direct sorting at scale $2^{192}$ and scans every rival. Use `--lean-only` to rebuild and replay the proofs.

For a full build, install Elan and a TeX distribution. Add Poppler for margin checks. From the repository root run

```sh
python -I scripts/verify_all.py --measure
```

The [guide](docs/reproducibility.md) describes the individual commands and the limits of the checks.

## Check the proof in Lean

The main project contains the analytic sources adapted from Robin1984 and PrimeNumberTheoremAnd. Its external packages are listed in the [Lake manifest](lean/lake-manifest.json). You can check the proof locally without an account on any verification service.

[Palomar v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) records one declaration, `A279609Registry.criteria`, at [commit `0d578ed`](https://github.com/yxchen-leo/A279609-RH/tree/0d578ed0f8abbd0e4b092d33cd9597bcd878ac56/lean). It combines all three equivalences of Theorem 1.1 (formerly Theorem 1). The Lean proof sources, comparison target and locked dependencies match those in GitHub v1.0.2. The supplementary checks of the first 22 values are separate.

Since v1.1.0, [Challenge.lean](lean/Challenge.lean) uses Mathlib alone to specify 13 targets. It contains one deliberate placeholder per statement. The [proof](lean/Solution.lean) imports the manuscript and numerical proofs without importing the specification. The comparison of the scaled sequence goes beyond the original catalogue problem. These additions fall outside the scope of Palomar v1. See the [porting notes](lean/PORTING.md).

[Palomar v2](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=2) records all [13 comparison targets](lean/comparator.json) at commit [`1470cb02`](https://github.com/yxchen-leo/A279609-RH/tree/1470cb02f60207e90b4cd53a7900bd949346e756/lean). They include the RH equivalences, the counterexample to the scaled conjecture and the position of the first decrease. The queue theorem and the two figure contacts are supporting results in that source tree. The registry lists only the 13 comparison targets. Section 8 explains why the statement comparison can omit [HistoricalRows.lean](lean/HistoricalRows.lean). The manuscript, historical data and external tests stay in the full repository under the [terms for each component](NOTICE.md).

Run `python -I scripts/verify_all.py --lean-only` with [Elan](https://github.com/leanprover/elan) from the repository root. It builds the two Lake targets, replays the 205 modules needed by the proof, checks the axiom dependencies of 176 declarations and compares all thirteen statements against fresh copies. A temporary Lean module checks the [computed data](computations/README.md) with seven further proofs. The command also compares every factor from the Lean pairing heap and Python’s binary heap. The [Lean proof](lean/README.md) covers the pairing heap. The Python run, file hashes and drawing coordinates have separate reproducibility checks.

## Manuscript and citation

[main.tex](paper/main.tex) includes the sections, vector diagram and bibliography. See [paper/README.md](paper/README.md) for clean builds and source packaging.

> Chen Yanxi. *The Riemann hypothesis and the Lagarias difference on colossally abundant numbers*. Preprint, revised 24 December 2026. [Earlier Hexagon version 2612.01228v7](https://hexagonmath.org/2612.01228v7).

Copyright 2026 Chen Yanxi. All rights reserved for this edition of the manuscript, including its TeX sources and PDF. Earlier [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) grants remain in force. The Lean development, computation programs, verification and build scripts and workflows use [Apache-2.0](LICENSE). See [NOTICE](NOTICE.md) for scope and third-party credits.

OpenAI Codex (including `gpt-6.3-astra` for this revision) helped develop the arguments, generate and test the code, and write most of the manuscript. Chen Yanxi has checked and understood part of the manuscript. [Section 8](paper/sections/08-formalization.tex) describes the scope of human and automated checks.
