# Proof outline

[Theorem 1.1](../paper/sections/01-introduction.tex) relates the Riemann hypothesis (RH) to a question of Gene Ward Smith about [OEIS A279609](https://oeis.org/A279609). A colossally abundant (CA) integer maximizes $\sigma(k)/k^{1+\varepsilon}$ over $k\ge 2$ for some $\varepsilon\gt 0$. List all these integers in increasing order and include tied maximizers.

Let $H_n$ denote the harmonic number and $\sigma(n)$ the divisor sum. Write

$$
B(n)=H_n+e^{H_n}\log H_n,\qquad D(n)=B(n)-\sigma(n),\qquad F(n)=\lfloor D(n)\rfloor.
$$

The four equivalent assertions are RH, monotonicity of $F$ on the CA numbers, eventual monotonicity of $F$ there, and a lower bound on $D$ there. Monotonicity always means nondecreasing.

## The common estimate

For consecutive CA numbers $m\lt n$, [Lemma 2.1](../paper/sections/02-support.tex) gives a power function $P(x)=Cx^{1+\varepsilon}$ that dominates the divisor sum and agrees with it at both endpoints. In the variable $s=\log x$, the quotient $P(x)/x=Ce^{\varepsilon s}$ is convex. If a concave function bounds this quotient at both endpoints, it bounds the quotient throughout. Lemma 2.2 uses this observation in both directions of the proof.

## From RH to monotonicity

1. Under RH, Robin's bound at the endpoints gives $P(x)/x\le e^\gamma\log\log x$ on the interval in Proposition 5.2.
2. For $\log n\ge 65536$, [Lemma 4.1 and Corollary 4.2](../paper/sections/04-exponent.tex) bound the supporting exponent. This controls $P'$.
3. [Lemma 5.1 and Proposition 5.2](../paper/sections/05-derivatives.tex) compare $P'$ to the derivative of a smooth extension of $B$. When $\log m\ge100$ as well, integration yields

$$
D(n)-D(m)\gt \frac{e^\gamma(n-m)}{100\log n}.
$$

4. [Lemma 6.1](../paper/sections/06-finite.tex) exhausts the 6,664 CA integers through an endpoint $v$ with $\log v\gt 65587$. Every later CA integer is a multiple of $v$, so Proposition 5.2 applies starting with the pair whose first member is $v$. In the finite range, $D$ increases at every step except from 6 to 12. Both floors there equal zero. Taking floors therefore gives monotonicity everywhere.

## Why the finite enumeration is complete

[Proposition 6.2](priority-queue.md) validates the priority queue used in Lemma 6.1. Each stored prime contributes one possible next prime-power layer. At a selection the lower bound for the winner exceeds every competing upper bound and the upper cutoff. Larger primes lie below the cutoff by the analytic bound. Backward induction from the terminal product proves that all 6,664 proposed choices pass this strict test. The [executable Lean queue](../lean/QueueRun.lean) computes those choices from scratch. At every prefix the product has the stated rank and the stored divisor sum is exact.

For the slope in Figure 1, the third crossing after 2 exchanges 12 and 60. [The exact contact theorem](../lean/FigureSupport.lean#L25) excludes every other integer at least 2. The finite enumeration and the formula for the floors use no historical data. [The comparison with the old table](../lean/HistoricalRows.lean#L36) uses the proved floors as inputs.

## From a lower bound to RH

A nondecreasing sequence is eventually nondecreasing. An eventually nondecreasing sequence of integers is bounded below because the omitted initial segment is finite. Since $D\ge F$, this implies a lower bound on $D$.

If RH fails, Robin's oscillation result gives arbitrarily large integers where the divisor sum exceeds a suitable bound. [Proposition 3.2](../paper/sections/03-converse.tex) shows that such excesses must also occur infinitely often among CA integers. Otherwise the concavity argument would extend an eventual upper bound from CA integers to all sufficiently large integers. Combining this with Lemma 3.1 forces $D$ to be unbounded below on the CA integers. This contradiction completes the cycle.

See the [theorem map](theorem-map.md) for Lean declarations and [Section 8](../paper/sections/08-formalization.tex) for the alternative formal arguments. The equivalences leave the truth of RH open.

## The two other criteria

[Corollary 1.2](../paper/sections/01-introduction.tex) uses the fact that Lagarias's criterion gives $D(n)\gt 0$ under RH for every $n\gt 1$. In the other direction, nonnegativity of the integer terms already bounds $D$ below on the CA numbers. The [indexing proof](../lean/Indexed.lean) shows that the increasing enumeration reaches every maximizer. In particular, checking all pairs and checking monotonicity of the sequence give the same condition.

[Corollary 3.3](../paper/sections/03-converse.tex) concerns the non-strict inequality $\sigma(k)/k\le e^\gamma\log\log k$ at every integer $k\gt5040$. It follows from Robin's bound under RH. Failure of RH gives infinitely many strict violations by (3.2). The [Lean equivalence](../lean/Scaled.lean) therefore identifies H3, the premise still needed in the catalogue reduction, without assuming it.

## A separate comparison after scaling

Write $a_j=F(c_j)$ starting with $c_1=2$. There are three different comparisons.

| Sequence | Conclusion |
|---|---|
| $D(c_j)$ | It falls from input 6 to 12. Under RH this is its only non-increasing step. |
| $a_j$ | The two floors at 6 and 12 are zero. Nondecrease everywhere is equivalent to RH. |
| $a_j/2^j$ | Unconditionally, the first decrease is from position 24 to 25. |

For the last row it suffices to compare $a_{j+1}$ with $2a_j$. The [order argument](../lean/OEISAudit.lean) and its [three-step extension](../lean/Scaled.lean) fix the inputs. Sharper bounds on the harmonic remainder, logarithm and exponential determine each floor. The first two comparisons give equality, the next 21 give strict increases after scaling, and the last falls short of doubling by 718636135679194643. See [Theorem 7.1](../paper/sections/07-intervals.tex) for the calculation.
