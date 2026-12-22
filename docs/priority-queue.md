# Why the priority queue is correct

[Proposition 6.2](../paper/sections/06-finite.tex) concerns a finite enumeration. The [executable Lean program](../lean/QueueRun.lean) starts with product and divisor sum both equal to 1. Its only argument is a bound on the number of selections. It computes the prime list and the interval endpoints itself. It never reads the recorded choices.

## What Lean proves

The declarations below are in the namespace `A279609Queue`.

| Declaration | Guarantee |
| --- | --- |
| [`choose_sound`](../lean/QueueRates.lean#L223) | At any positive product with a correctly represented queue, an emission selects the unique greatest next rate among all primes, above the cutoff. A normal stop puts every next rate below it. |
| [`run_sound`](../lean/QueueRates.lean#L252) | For any such state initialized with its exact divisor sum, every successful run follows the real rates, stops at the cutoff and returns the correct product and divisor sum. |
| [`enumerate_sound`](../lean/QueueRates.lean#L270) | The same guarantee applies from the initial state, with no hypothesis about a recorded list. |
| [`execution`](../lean/QueueCorrect.lean#L93) | For every natural number `fuel`, `enumerate fuel` returns `none` below 6,664 and the same specified result at every limit of 6,664 or more. |
| [`correctness`](../lean/QueueCorrect.lean#L158) | The result contains all 6,664 factors. The product of its first $i+1$ factors is `IndexAudit.c i` for every $0\le i\lt 6664$. The heap and divisor sum are correct at every prefix. The theorem also gives global separation, the exact least integer gap, terminal cutoff and exhaustiveness. |

The initial factor is 2. The remaining 6,663 multipliers move from one colossally abundant integer to the next. All ranks here count every maximizer, including any ties. The proof needs no hypothesis about ties beyond the last product and no assumption of RH.

## One extraction

At a positive product $u$ set $b_p=\sigma(p^{\nu_p(u)})$. For each prime $p\le T=65536$, the queue stores $p$, $b_p$ and lower and upper integer numerators $\ell_p,h_p$. With $Q=2^{96}$ the bounds enclose

$$
R_p(u)=\frac{\log(1+1/(p b_p))}{\log p}.
$$

For the cutoff $\tau=\log(1+1/T)/\log T$ write $t_-,t_+$ for the two numerators. The [rate proof](../lean/QueueRates.lean#L157) handles the logarithmic series, directed rounding and positive denominator. For primes above $T$ the [cutoff bound](../lean/Cutoff.lean) already gives a rate strictly below $\tau$.

1. The [pairing heap](../lean/QueueHeap.lean) puts a largest $h_p$ at the root. Linking trees and merging the children after a removal preserve heap order and the multiset of entries. The [representation invariant](../lean/QueueInvariant.lean) puts exactly one entry in the heap for each of the 6,542 primes.
2. If the root satisfies $h_p\lt t_-$, the run halts. Otherwise remove that root. The new root bounds *every* remaining prime. Accept only when $\ell_p\gt\max(t_+,\max_{q\ne p}h_q)$, where the inner maximum ranges over the other stored primes. This strict test eliminates any dependence on how ties are broken.
3. Put $b=b_p$ and update the product to $up$ and the divisor sum to $(\sigma(u)/b)(pb+1)$. The division is exact. Reinsert $p$ with sum $pb+1$. Every other prime has its previous valuation. [`Tracks`](../lean/QueueCorrect.lean#L127) relates these actual actions, including the gap and divisor-sum update, to each successive heap.

An invalid selection or inexact division yields `none`. A final stop is allowed even when the remaining selection budget is zero. Soundness alone does not assert that all guards succeed.

## Why this run succeeds

[QueueOrder.lean](../lean/QueueOrder.lean) uses a proposed list as proof data. For a proposed exponent $a$ it checks that $p^a$ divides the current product and $p^{a+1}$ does not. Fourteen blocks of at most 512 entries cover all 6,664 selections. At the last product a separate sweep in 32 parts checks the valuation and strict upper bound of every queued prime.

Write $s=987584540354195445$. Each selected lower numerator is at least $t_++s$ and dominates the next selected upper numerator by at least $s$. These adjacent tests suffice by [backward induction](../lean/QueueCorrect.lean#L15). At the endpoint all remaining upper numerators are below $t_-$. One step earlier, the next selected prime satisfies the adjacent test, while the other entries keep their bounds. Thus every proposed winner beats all its competitors by at least $s$. At the last selection the lower numerator equals $t_++s$, so the smallest observed gap is exactly $s$. This is a gap between **integer interval endpoints**. It is distinct from the margin used to compare the Lagarias differences.

[`run_spec`](../lean/QueueCorrect.lean#L70) turns these inequalities into an equality for the executable program on any representing heap with the specified chain and terminal bound. The [enumeration proof](../lean/Finite.lean) identifies the resulting products and shows that no member was skipped.

## Reproduce the comparison

From the repository root, run

```sh
python -I scripts/verify_all.py --lean-only
```

With the project already built, `python -I scripts/check_queue.py` repeats the executable comparison and the dependency check. The [driver](../scripts/RunQueue.lean) imports only `QueueRun`. The [comparison](../scripts/check_queue.py) records the independent [Appendix A program](../verification/verify.py) using Python’s `heapq`, compares all choices and the minimum gap, reconstructs the 94,624-bit terminal product and its divisor sum by prime powers, and checks all 13,326 bytes after the initial selection against the Lean proof data. See the [recorded output](../verification/queue.log).

The [dependency check](../scripts/CheckDependencies.lean) follows references in the types and bodies of compiled project declarations, including private proofs. It checks that `enumerate` and `enumerate_sound` do not depend on the stored multipliers, endpoint, encoded trace, prescribed separation or historical values. As a control it requires the concrete proof to use the trace. It also checks that the two fixed lists for the historical comparison occur in `A279609History.exact_rows` and are absent from `IndexAudit.first22` and the thirteen targets. This check concerns references to the named constants. Kernel replay checks the proofs themselves.

A [third calculation](../computations/order.py) constructs all eligible layers by trial division and direct rational bounds at scale $2^{192}$. It sorts them, checks interval containment and scans the remaining candidates at each step. Run `python -I computations/order.py` without Lean for this comparison.

The kernel proves the mathematical specification of the Lean implementation. The test compares the two executions for these parameters. It gives no general verification of CPython, its binary heap, a compiler or SHA-256. The separate [integer comparison](../lean/NumericalTable.lean) and [first scaled decrease](../lean/Scaled.lean) address the values of the sequence.
