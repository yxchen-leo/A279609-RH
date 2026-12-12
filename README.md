# OEIS A279609 and the Riemann hypothesis

**Chen Yanxi** · December 2026 · [English preprint](paper/A279609.pdf) · [Main Lean theorem](lean/Equivalence.lean) · [Verification log](lean/Verification.txt) · [中文说明](README.zh-CN.md)

Does the integer part of the Lagarias difference ever decrease along the colossally abundant numbers? Gene Ward Smith posed this question in [OEIS A279609](https://oeis.org/A279609). The first terms are `0, 0, 0, 2, 6, 34`. The distinction between a real number and its integer part matters here. The difference drops from about 0.83 at 6 to about 0.32 at 12, while both integer parts are zero.

## The result

For each positive integer $n$, define the harmonic number $H_n = \sum_{k=1}^{n} 1/k$. Let $\sigma(n)$ be the sum of the positive divisors of $n$. Write

$$
D(n)=H_n+e^{H_n}\log H_n-\sigma(n),\qquad F(n)=\lfloor D(n)\rfloor.
$$

An integer $n>1$ is *colossally abundant* if, for some $\varepsilon>0$, it maximizes $\sigma(k)/k^{1+\varepsilon}$ over all integers $k>1$. Include all ties and list the maximizers in increasing order.

**Theorem 1.** The following four statements are equivalent.

1. The Riemann hypothesis holds.
2. $F$ is nondecreasing on the colossally abundant numbers.
3. $F$ is eventually nondecreasing on those numbers.
4. $D$ is bounded below on those numbers.

The equivalence leaves the truth of the Riemann hypothesis open. The Lean proof uses Mathlib's `RiemannHypothesis` and the [Left to Solve problem statement](https://lefttosolve.com/p/oeis-a279609/). The main equivalence is

```lean
theorem rh_iff_monotonicity :
    RiemannHypothesis ↔ OMA.S_oeis_a279609.Monotonicity
```

| Proof component | Where to look |
| --- | --- |
| All three equivalences | [`A279609Equivalence.main`](lean/Equivalence.lean) |
| Monotonicity implies RH | [`rh_of_monotonicity`](lean/Reverse.lean), [transfer from CA numbers](lean/ReverseCore.lean), [shifted logarithm](lean/ReverseBound.lean), [endpoint bounds](lean/ReverseEndpoints.lean) |
| RH implies monotonicity | [Analytic and finite ranges](lean/ForwardCore.lean), [extended certificate](lean/Extended.lean) |
| Proposition 5, negative excursions if RH fails | [`A279609Converse.proposition5`](lean/Oscillation.lean) |
| Equation (12), strict growth under Robin's bound | [`A279609Growth.equation12`](lean/Growth.lean) |
| Original definitions, finite prefix, support and derivative estimates | [`A279609.lean`](lean/A279609.lean) |

## Quantitative bounds

**Proposition 5.** If RH fails, there is an exponent $`0<\beta<1/2`$ for which infinitely many colossally abundant numbers satisfy

$$
D(n)<-\frac{n\log\log n}{(\log n)^\beta}.
$$

The proof takes $`b=1`$ in the paper's statement. Section 8 explains how the Lean proof chooses the exponent.

**Equation (12).** Let $`m<n`$ be consecutive colossally abundant numbers with $`\log m\ge 100`$ and $`\log n\ge 65\,536`$. Robin's bound at the two endpoints suffices for

$$
D(n)-D(m)>\frac{e^\gamma(n-m)}{100\log n}.
$$

Here $`\gamma`$ is Euler's constant. The [axiom audit](lean/Verification.txt) reports only `propext`, `Classical.choice` and `Quot.sound` for Theorem 1 and both quantitative results.

## Reproduce the calculations

From the repository root, use Python 3.10 or later with the standard library.

```sh
python -I verification/check.py
```

This checks file digests, compares the program in Appendix A with [verify.py](verification/verify.py), and checks all 6,663 prime multipliers against the Lean data. It also regenerates [Extended.lean](lean/Extended.lean) in a temporary directory. The extension adds 857 transitions, making 7,520 in total from 2, to reach the analytic threshold $`\log n \ge 74\,500`$. The Lean kernel checks the integer witnesses.

## Check the proof in Lean

Use [Elan](https://github.com/leanprover/elan) with Lean 4.33.1. The [manifest](lean/lake-manifest.json) fixes the dependency revisions. Run the following from the repository root. The first build may take considerable time.

```sh
cd lean
lake exe cache get
lake build +Equivalence:olean
lake env lean Equivalence.lean
lake env lean -j1 --run Replay.lean A279609 ReverseCore ReverseBound ReverseEndpoints Reverse Oscillation Extended Growth ForwardCore Equivalence
```

The cache command is optional. The last command replays the declarations in the ten project modules using Lean's kernel and each module's imported environment. The Python checks can be run separately. See the [reproduction notes](lean/README.txt) for details.

## Manuscript and citation

The [11-page PDF](paper/A279609.pdf) was compiled from [main.tex](paper/main.tex) and [support.pdf](paper/support.pdf). From the `paper` directory, run `tectonic main.tex` or run `pdflatex -no-shell-escape main.tex` twice. The [figure script](verification/figure.py) requires ReportLab only if you want to regenerate the figure.

> Chen Yanxi. *The Riemann hypothesis and the Lagarias difference on colossally abundant numbers*. Preprint, revised 12 December 2026. [Repository and citation metadata](CITATION.cff).

The manuscript is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [NOTICE](NOTICE.md) for source credits and software licenses. OpenAI Codex helped develop the arguments, generate and test the code, and write most of the manuscript. At the time of deposit, the manuscript had not undergone human mathematical verification.
