# OEIS A279609 and the Riemann hypothesis

**Chen Yanxi** · December 2026 · [English preprint](https://github.com/yxchen-leo/A279609-RH/blob/main/paper/A279609.pdf) · [Main Lean theorem](lean/Equivalence.lean) · [Verification log](lean/Verification.txt) · [中文说明](README.zh-CN.md) · [Prove2.me](https://prove2.me/theorems/02167da3-d204-57b3-abdf-0ce4c6049e46)

The [manuscript and its source files](https://github.com/yxchen-leo/A279609-RH/tree/main/paper) are maintained on `main`. This branch contains the **complete Lean 4.33.1 proof** of the same results. It builds independently of `main` and Prove2.me. The [Lean 4.35.0 project](https://github.com/yxchen-leo/A279609-RH/tree/main/lean) has a separate toolchain and dependency cache.

Is the floor of the Lagarias difference nondecreasing along the colossally abundant numbers? Gene Ward Smith posed this question in [OEIS A279609](https://oeis.org/A279609). The first terms are `0, 0, 0, 2, 6, 34`. The difference drops from about 0.83 at 6 to about 0.32 at 12, while both floors are zero.

## The result

For each positive integer $n$, define the harmonic number $H_n = \sum_{k=1}^{n} 1/k$. Let $\sigma(n)$ be the sum of the positive divisors of $n$. Write

$$
D(n)=H_n+e^{H_n}\log H_n-\sigma(n),\qquad F(n)=\lfloor D(n)\rfloor.
$$

An integer $n\gt 1$ is *colossally abundant* if, for some $\varepsilon\gt 0$, it maximizes $\sigma(k)/k^{1+\varepsilon}$ over all integers $k\gt 1$. Include all ties and list the maximizers in increasing order.

**Theorem 1.** The following four statements are equivalent.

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
| Lemmas 2–4, Corollary 7 and Lemma 8 | [Common support, transfer, harmonic and derivative bounds](lean/PaperLemmas.lean), [calculus and prime estimates](lean/Details.lean) |
| Equations (4) and (5) | [Robin and oscillation](lean/RobinProof.lean), [initial range](lean/Startup.lean), [finite CA comparisons](lean/RobinRows.lean) |
| Power layers, ties and Lemma 6 | [Layer decomposition](lean/Layers.lean), [large prime power](lean/A279609.lean) |
| Lemma 10 and the unique drop in the real difference | [`lemma10` and `unique_drop`](lean/Finite.lean), [exhaustion](lean/Enumeration.lean), [endpoint and first terms](lean/Numbers.lean) |
| Ordering, cutoff and all maximizers at each crossing | [Cutoff](lean/Cutoff.lean), [supporting parameters](lean/SupportPath.lean) |
| Series, rounding and numerical table | [Remainders](lean/Intervals.lean), [directed rounding](lean/Rounding.lean), [prime count](lean/PrimeCount.lean), [integer table](lean/NumericalTable.lean) |
| All three equivalences | [`A279609Equivalence.main`](lean/Equivalence.lean) |
| Monotonicity implies RH | [`rh_of_monotonicity`](lean/Reverse.lean), [transfer from CA numbers](lean/ReverseCore.lean), [shifted logarithm](lean/ReverseBound.lean), [endpoint bounds](lean/ReverseEndpoints.lean) |
| RH implies monotonicity | [Analytic and finite ranges](lean/ForwardCore.lean), [extended certificate](lean/Extended.lean) |
| Proposition 5, negative excursions if RH fails | [`A279609Converse.proposition5`](lean/Oscillation.lean) |
| Equation (12), strict growth under Robin's bound | [`A279609Growth.equation12`](lean/Growth.lean) |
| Original definitions, finite prefix, support and derivative estimates | [`A279609.lean`](lean/A279609.lean) |

## The finite lemma

[Lemma 10](lean/Finite.lean) counts the CA numbers themselves. There are 6,664 in the closed interval from 2 through the certified endpoint $v$. Every later CA number is a multiple of $v$. Of the 6,663 consecutive comparisons, 6,662 give strict growth before taking floors. The one decrease from 6 to 12 leaves the floor unchanged. Under RH the same pair is the only decrease on the entire sequence.

The [interval calculation](lean/NumericalTable.lean) checks the reported integer margins in fourteen blocks after the first three products. Both minima occur at the last selection. The proof of Lemma 10 uses a separate certificate of strict growth. Neither mathematical proof depends on running Python.

## Quantitative bounds

**Proposition 5.** If RH fails, there are constants $b\gt 0$ and $0 \lt \beta \lt 1/2$ for which infinitely many colossally abundant numbers satisfy

$$
D(n) \lt -b\frac{n\log\log n}{(\log n)^\beta}.
$$

The [independent oscillation proof](lean/Oscillation.lean) takes $b=1$. The [transfer argument](lean/Analytic.lean) uses the exponent from (5) and takes $b=c/4$. Section 8 explains the logical dependencies.

**Equation (12).** Let $m \lt n$ be consecutive colossally abundant numbers with $\log m\ge 100$ and $\log n\ge 65536$. Robin's bound at the two endpoints suffices for

$$
D(n)-D(m) \gt \frac{e^\gamma(n-m)}{100\log n}.
$$

Here $\gamma$ is Euler's constant. The [axiom audit](lean/Verification.txt) reports only `propext`, `Classical.choice` and `Quot.sound` for Theorem 1 and both quantitative results.

## Reproduce the calculations

From the repository root, use Python 3.10 or later with the standard library.

```sh
python -I verification/check.py
```

This verifies the Lean file digests, runs the [integer calculation](verification/verify.py), and compares all 6,663 prime multipliers with the Lean data. It also regenerates [Extended.lean](lean/Extended.lean) in a temporary directory. The extension adds 857 transitions, making 7,520 in total from 2, to reach the analytic threshold $\log n \ge 74500$. The Lean kernel checks the integer witnesses.

To compare the local program with Appendix A as well, pass `--paper-dir` to the same command followed by the path to a local copy of [the manuscript directory on main](https://github.com/yxchen-leo/A279609-RH/tree/main/paper). This optional check compares the program and the published digest. The default checks use only this branch.

## Prove2.me verification

[Prove2.me](https://prove2.me/theorems/02167da3-d204-57b3-abdf-0ce4c6049e46) lists the result as `Proved` and links to this `lean4.33.1` branch as its source. The [platform proof](prove2me/README.md) states all three equivalences in Theorem 1, including every tied maximizer. It uses three estimates from the platform library and proves both directions. The [full manuscript proof](lean/Paper.lean) uses the pinned dependencies and can be checked independently of Prove2.me. Run `python -I prove2me/build.py` from the root to check the accepted file digest.

## Check the proof in Lean

Use [Elan](https://github.com/leanprover/elan) with Lean 4.33.1. The [manifest](lean/lake-manifest.json) fixes the dependency revisions. Run the following from the repository root. The first build may take considerable time.

```sh
cd lean
lake exe cache get
lake build +Paper:olean
lake env lean Paper.lean
lake env lean -j1 --run Replay.lean A279609 ReverseCore ReverseBound ReverseEndpoints Reverse Oscillation Extended Growth ForwardCore Equivalence PaperLemmas Enumeration Numbers Finite Startup Intervals Layers Cutoff RobinRows RobinProof LagariasFinite Analytic SupportPath Background PrimeCount Rounding Details NumericalTable Paper
```

The cache command is optional. `Paper.lean` checks the declarations for the ten numbered results, equations (1)–(17) and supporting calculations. The last command replays all 29 project modules in Lean's kernel with their imports. The Python check reproduces the program output, compares the multiplier list and checks file hashes. There is no formal proof about the Python runtime, the heap implementation or SHA-256. See the [reproduction notes](lean/README.txt) for details.

## Manuscript and citation

[Read the paper](https://github.com/yxchen-leo/A279609-RH/blob/main/paper/A279609.pdf) or see the [TeX source, figure and build instructions](https://github.com/yxchen-leo/A279609-RH/tree/main#manuscript-and-citation).

> Chen Yanxi. *The Riemann hypothesis and the Lagarias difference on colossally abundant numbers*. Preprint, December 2026. [Repository and citation metadata](CITATION.cff).

The Lean proof code is available under [Apache-2.0](LICENSE). The manuscript is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [NOTICE](NOTICE.md) for source credits and software licenses. OpenAI Codex helped develop the arguments, generate and test the code, and write most of the manuscript. At the time of deposit, the manuscript had not undergone human mathematical verification.
