# OEIS A279609 and the Riemann hypothesis

**Chen Yanxi** · [Read the paper](output/A279609.pdf) · [Lean proof](lean/Paper.lean) · [Hexagon](https://hexagonmath.org/2612.01228) · [Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) · [Releases](https://github.com/yxchen-leo/A279609-RH/releases) · [中文说明](README.zh-CN.md)

GitHub release v1.0.1 pairs the [manuscript](paper/) of 18 December 2026 with its Lean 4.35.0 proof. Hexagon and Palomar use separate version numbers. The [13-page PDF](output/A279609.pdf) and [self-contained TeX archive](output/A279609-source.zip) come from these sources. Hexagon displays the latest approved version, which can lag behind the repository during review.

| Goal | Start here |
| --- | --- |
| Understand the argument | [Proof outline](docs/proof-outline.md) · [Numbered results and Lean proofs](docs/theorem-map.md) |
| Inspect the formalization | [Lean project](lean/README.md) · [Machine-readable index](formalization.yaml) · [Independent statement](lean/Challenge.lean) |
| Reproduce the checks | [Instructions](docs/reproducibility.md) · [Computations](computations/) · [Verification records](verification/) |
| Cite or reuse the work | [BibTeX](citation.bib) · [Citation metadata](CITATION.cff) · [Revision history](HISTORY.md) · [Credits and AI use](docs/contributions.md) |

Choose one branch to check the proofs. Each branch proves all three equivalences and the supporting results in the paper using its own Lean project. The two builds use different toolchains and caches.

| Branch | Lean | Proof in manuscript order | Additional checks |
| --- | --- | --- | --- |
| [main](https://github.com/yxchen-leo/A279609-RH/tree/main) | 4.35.0 | [Paper.lean](lean/Paper.lean) | [Palomar comparison](lean/PORTING.md) |
| [lean4.33.1](https://github.com/yxchen-leo/A279609-RH/tree/lean4.33.1) | 4.33.1 | [Paper.lean](https://github.com/yxchen-leo/A279609-RH/blob/lean4.33.1/lean/Paper.lean) | [Prove2.me adaptation](https://github.com/yxchen-leo/A279609-RH/tree/lean4.33.1/prove2me) |

Is the floor of the Lagarias difference nondecreasing along the colossally abundant numbers? Gene Ward Smith posed this question in [OEIS A279609](https://oeis.org/A279609). The first six terms are `0, 0, 0, 2, 6, 34`. The difference drops from about 0.83 at 6 to about 0.32 at 12, while both floors are zero.

Position 1 corresponds to the input 2. The [OEIS table](https://oeis.org/A279609/b279609.txt) consulted on 15 December 2026 labels that term 2. Its values at positions 14–22 are smaller than the floors defined by the formula. At position 14 the input is 367,567,200 and the floor is 81,053,642, compared with 81,053,635 in the table. See the [22 calculations](computations/data/positions.csv) and the [Lean proof of the first 22 terms](computations/lean/OEISAudit.lean).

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

| Proof component | Where to look |
| --- | --- |
| Full proof in manuscript order and statement checks | [`A279609Paper.main`](lean/Paper.lean) |
| Background results and the Lagarias criterion | [Divisor bounds, unboundedness and the criterion](lean/Background.lean), [strict inequalities up to 5,040](lean/LagariasFinite.lean) |
| Lemmas 2.1, 2.2 and 3.1, Corollary 4.2 and Lemma 5.1 | [Common support, transfer, harmonic and derivative bounds](lean/PaperLemmas.lean), [calculus and prime estimates](lean/Details.lean) |
| Equations (3.1) and (3.2) | [Robin and oscillation](lean/RobinProof.lean), [initial range](lean/Startup.lean), [finite CA comparisons](lean/RobinRows.lean) |
| Power layers, ties and Lemma 4.1 | [Layer decomposition](lean/Layers.lean), [large prime power](lean/A279609.lean) |
| Lemma 6.1 and the unique drop in the real difference | [`lemma10` and `unique_drop`](lean/Finite.lean), [exhaustion](lean/Enumeration.lean), [endpoint and first terms](lean/Numbers.lean) |
| Ordering, cutoff and all maximizers at each crossing | [Cutoff](lean/Cutoff.lean), [supporting parameters](lean/SupportPath.lean) |
| Series, rounding and numerical table | [Remainders](lean/Intervals.lean), [directed rounding](lean/Rounding.lean), [prime count](lean/PrimeCount.lean), [integer table](lean/NumericalTable.lean) |
| All three equivalences | [`A279609Equivalence.main`](lean/Equivalence.lean) |
| Monotonicity implies RH | [`rh_of_monotonicity`](lean/Reverse.lean), [transfer from CA numbers](lean/ReverseCore.lean), [shifted logarithm](lean/ReverseBound.lean), [endpoint bounds](lean/ReverseEndpoints.lean) |
| RH implies monotonicity | [Analytic and finite ranges](lean/ForwardCore.lean), [extended certificate](lean/Extended.lean) |
| Proposition 3.2, negative excursions if RH fails | [`A279609Converse.proposition5`](lean/Oscillation.lean) |
| Equation (5.3), strict growth under Robin's bound | [`A279609Growth.equation12`](lean/Growth.lean) |
| Original definitions, finite prefix, support and derivative estimates | [`A279609.lean`](lean/A279609.lean) |

## The finite lemma

[Lemma 6.1](lean/Finite.lean) counts the CA numbers themselves. There are 6,664 in the closed interval from 2 through the certified endpoint $v$. Every later CA number is a multiple of $v$. Of the 6,663 consecutive comparisons, 6,662 give strict growth before taking floors. The one decrease from 6 to 12 leaves the floor unchanged. Under RH the same pair is the only decrease on the entire sequence.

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

From the repository root, use Python 3.10 or later with the standard library.

```sh
python -I scripts/verify_all.py --quick
```

This checks file digests, compares the program in Appendix A with [verify.py](verification/verify.py), and checks all 6,663 prime multipliers against the Lean data. It also regenerates [Extended.lean](lean/Extended.lean) in a temporary directory. The extension adds 857 transitions, making 7,520 in total from 2, to reach the analytic threshold $\log n \ge 74500$. The Lean kernel checks the integer witnesses.

For a full build, install Elan and a TeX distribution. Add Poppler for margin checks. From the repository root run

```sh
python -I scripts/verify_all.py --measure
```

The [guide](docs/reproducibility.md) describes the individual commands and the limits of the checks.

## Check the proof in Lean

The main project contains the analytic sources adapted from Robin1984 and PrimeNumberTheoremAnd. Its external packages are listed in the [Lake manifest](lean/lake-manifest.json). The proof of the paper is independent of the other branch and of the verification services.

The [Palomar verification record](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) covers the three equivalences of Theorem 1.1. The [Palomar specification](lean/Challenge.lean) states the three equivalences using Mathlib alone. Its single placeholder belongs to the independent statement. The [proof](lean/Solution.lean) imports the manuscript development and identifies the two formulas for the integer term. See the [porting notes](lean/PORTING.md) for the exact scope, the adapted analytic libraries and the Lean 4.33.1 project.

Run `python -I scripts/verify_all.py --lean-only` from the repository root with [Elan](https://github.com/leanprover/elan). This builds the two targets, replays all 190 local modules in the proof, audits 83 paper declarations plus the registry theorem, and checks the statement locally. A separate computation verifies the first 22 ordered inputs and their floors in Lean. See the [Lean instructions](lean/README.md) for manual commands. The independent Python checks cover the computations and file hashes. The Python runtime, heap implementation and SHA-256 are outside the formal proof.

## Manuscript and citation

[main.tex](paper/main.tex) includes the sections, vector diagram and bibliography. See [paper/README.md](paper/README.md) for clean builds and source packaging.

> Chen Yanxi. *The Riemann hypothesis and the Lagarias difference on colossally abundant numbers*. Preprint, revised 18 December 2026. [Hexagon 2612.01228](https://hexagonmath.org/2612.01228).

Copyright 2026 Chen Yanxi. All rights reserved for this edition of the manuscript, including its TeX sources and PDF. Earlier [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) grants remain in force. The Lean development, computation programs, verification and build scripts and workflows use [Apache-2.0](LICENSE). See [NOTICE](NOTICE.md) for scope and third-party credits.

OpenAI Codex helped develop the arguments, generate and test the code, and write most of the manuscript. Chen Yanxi has checked and understood part of the manuscript. [Section 8](paper/sections/08-formalization.tex) describes the scope of human and automated checks.
