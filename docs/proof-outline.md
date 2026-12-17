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

## From a lower bound to RH

A nondecreasing sequence is eventually nondecreasing. An eventually nondecreasing sequence of integers is bounded below because the omitted initial segment is finite. Since $D\ge F$, this implies a lower bound on $D$.

If RH fails, Robin's oscillation result gives arbitrarily large integers where the divisor sum exceeds a suitable bound. [Proposition 3.2](../paper/sections/03-converse.tex) shows that such excesses must also occur infinitely often among CA integers. Otherwise the concavity argument would extend an eventual upper bound from CA integers to all sufficiently large integers. Combining this with Lemma 3.1 forces $D$ to be unbounded below on the CA integers. This contradiction completes the cycle.

See the [theorem map](theorem-map.md) for Lean declarations and [Section 8](../paper/sections/08-formalization.tex) for the alternative formal arguments. The equivalences leave the truth of RH open.
