# From the paper to Lean

The [paper](../output/A279609.pdf) contains 14 numbered results and 17 numbered equations. The [index](statement-index.yaml) gives the file and line for each of 176 audited declarations. A row below points to the declaration closest to the printed statement. The proof may use additional lemmas.

This edition counts the first colossally abundant integer, 2, as position 1. Lean starts at index 0. In particular, `a 23` is the 24th term. The second column below gives the numbering through [Hexagon v5](https://hexagonmath.org/2612.01228v5). A dash marks a new result. Existing Lean identifiers retain the earlier numbering.

## Numbered results

| This edition | Through v5 | Content | Lean |
|---|---|---|---|
| [Theorem 1.1](../paper/sections/01-introduction.tex) | Theorem 1 | The three equivalences | [`A279609Paper.main`](../lean/Paper.lean#L95) |
| [Corollary 1.2](../paper/sections/01-introduction.tex) | — | Nonnegativity on the colossally abundant numbers | [`A279609Registry.nonnegative`](../lean/Solution.lean#L86) |
| [Lemma 2.1](../paper/sections/02-support.tex) | Lemma 2 | A common supporting line | [`A279609PaperReview.lemma2`](../lean/PaperLemmas.lean#L20) |
| [Lemma 2.2](../paper/sections/02-support.tex) | Lemma 3 | Transfer from the endpoints | [`A279609PaperReview.lemma3`](../lean/PaperLemmas.lean#L40) |
| [Lemma 3.1](../paper/sections/03-converse.tex) | Lemma 4 | Upper bound for the harmonic expression | [`A279609PaperReview.lemma4`](../lean/PaperLemmas.lean#L71) |
| [Proposition 3.2](../paper/sections/03-converse.tex) | Proposition 5 | Negative excursions if RH fails | [`A279609Converse.proposition5`](../lean/Oscillation.lean#L107) |
| [Corollary 3.3](../paper/sections/03-converse.tex) | — | The non-strict Robin condition H3 is equivalent to RH | [`A279609Registry.robin_criterion`](../lean/Solution.lean#L90) |
| [Lemma 4.1](../paper/sections/04-exponent.tex) | Lemma 6 | A large prime power dividing the endpoint | [`CA279609.large_prime_power`](../lean/A279609.lean#L432) |
| [Corollary 4.2](../paper/sections/04-exponent.tex) | Corollary 7 | Bound for a supporting parameter | [`A279609PaperReview.corollary7`](../lean/PaperLemmas.lean#L124) |
| [Lemma 5.1](../paper/sections/05-derivatives.tex) | Lemma 8 | A strict derivative bound | [`A279609PaperReview.lemma8`](../lean/PaperLemmas.lean#L137) |
| [Proposition 5.2](../paper/sections/05-derivatives.tex) | Proposition 9 | Growth on a high consecutive pair | [`A279609Registry.growth`](../lean/Solution.lean#L104) |
| [Lemma 6.1](../paper/sections/06-finite.tex) | Lemma 10 | Finite enumeration and the unique decrease | [`A279609Finite.lemma10`](../lean/Finite.lean#L85) |
| [Proposition 6.2](../paper/sections/06-finite.tex) | — | Correctness of the executable priority queue | [`A279609Queue.correctness`](../lean/QueueCorrect.lean#L158) |
| [Theorem 7.1](../paper/sections/07-intervals.tex) | — | First scaled decrease, at positions 24 and 25 | [`A279609Registry.first_scaled_drop`](../lean/Solution.lean#L154) |

Theorem 1.1 has a second assembly in [`A279609Equivalence.main`](../lean/Equivalence.lean#L48). The [independent specification](../lean/Challenge.lean) and the [proof](../lean/Solution.lean) compare thirteen targets. The [original Palomar entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) compares the conjunction in Theorem 1.1 at its original commit.

For Lemma 2.2, [`A279609PaperReview.lemma3_integer`](../lean/PaperLemmas.lean#L56) gives the integer version. The converse uses [`A279609Analytic.transfer_oscillation`](../lean/Analytic.lean#L138) and [`A279609Paper.unbounded_of_excursions`](../lean/Paper.lean#L60). Proposition 5.2 assumes Robin’s inequality at the two endpoints. The earlier [`A279609Growth.equation12`](../lean/Growth.lean#L91) specializes the uniform bound to obtain these hypotheses. See [`A279609Registry.exception`](../lean/Solution.lean#L113) for the exceptional step under RH.

## Equations

| This edition | Through v5 | Content | Lean |
|---|---|---|---|
| [(1.1)](../paper/sections/01-introduction.tex) | (1) | Floor identity | [`A279609Certificate.floor_realGap`](../lean/A279609.lean#L1245) |
| [(1.2)](../paper/sections/01-introduction.tex) | (2) | Maximizers including ties | [`CA279609.ca_iff`](../lean/A279609.lean#L178) |
| [(2.1)](../paper/sections/02-support.tex) | (3) | Support at both endpoints | [`A279609PaperReview.lemma2`](../lean/PaperLemmas.lean#L20) |
| [(3.1)](../paper/sections/03-converse.tex) | (4) | Robin bound under RH | [`A279609Robin.equation4`](../lean/RobinProof.lean#L57) |
| [(3.2)](../paper/sections/03-converse.tex) | (5) | Oscillation if RH fails | [`A279609Robin.equation5`](../lean/RobinProof.lean#L74) |
| [(3.3)](../paper/sections/03-converse.tex) | (6) | Harmonic remainder | [`A279609Intervals.equation6`](../lean/Intervals.lean#L74) |
| [(4.1)](../paper/sections/04-exponent.tex) | (7) | Prime-power growth rates | [`A279609Layers.equation7`](../lean/Layers.lean#L15) |
| [(4.2)](../paper/sections/04-exponent.tex) | (8) | Expansion by prime layers | [`A279609Layers.equation8`](../lean/Layers.lean#L56) |
| [(4.3)](../paper/sections/04-exponent.tex) | (9) | Exponent estimate | [`A279609PaperReview.corollary7`](../lean/PaperLemmas.lean#L124) |
| [(5.1)](../paper/sections/05-derivatives.tex) | (10) | Derivative of the harmonic interpolation | [`A279609Details.hprime`](../lean/Details.lean#L62) |
| [(5.2)](../paper/sections/05-derivatives.tex) | (11) | Strict lower bound for the derivative | [`A279609PaperReview.lemma8`](../lean/PaperLemmas.lean#L137) |
| [(5.3)](../paper/sections/05-derivatives.tex) | (12) | Growth estimate | [`A279609Registry.growth`](../lean/Solution.lean#L104) |
| [(6.1)](../paper/sections/06-finite.tex) | (13) | Terminal logarithms | [`A279609Numbers.endpoint_log`](../lean/Numbers.lean#L56) |
| [(6.2)](../paper/sections/06-finite.tex) | (14) | Next growth rate | [`A279609Certificate.rate_formula`](../lean/A279609.lean#L869) |
| [(6.3)](../paper/sections/06-finite.tex) | (15) | Separation test | [`A279609Path.interval_test`](../lean/SupportPath.lean#L34) |
| [(7.1)](../paper/sections/07-intervals.tex) | (16) | Logarithmic series remainder | [`A279609Intervals.equation16`](../lean/Intervals.lean#L43) |
| [(7.2)](../paper/sections/07-intervals.tex) | (17) | Normalized difference | [`A279609Certificate.normalized_formula`](../lean/A279609.lean#L1279) |


## What the comparison checks

The declarations below have separate specifications and proofs. The dates and versions of external records belong to those records. The comparison does not verify a website, certify the Python implementation or resolve RH.

| Declaration | Mathematical content |
|---|---|
| [`A279609Registry.criteria`](../lean/Solution.lean#L65) | Theorem 1.1, all three equivalences as one conjunction. |
| [`A279609Registry.all_pairs`](../lean/Solution.lean#L75) | Section 1, the all-pairs statement and the sequence indexed in increasing order. |
| [`A279609Registry.shifted`](../lean/Solution.lean#L82) | Section 1, the criterion after deleting an arbitrary finite prefix. |
| [`A279609Registry.nonnegative`](../lean/Solution.lean#L86) | Corollary 1.2, nonnegativity at every colossally abundant argument. |
| [`A279609Registry.robin_criterion`](../lean/Solution.lean#L90) | Corollary 3.3, equivalence of the non-strict Robin bound (H3) and RH. |
| [`A279609Registry.excursions`](../lean/Solution.lean#L97) | Proposition 3.2, negative excursions on colossally abundant integers if RH fails. |
| [`A279609Registry.growth`](../lean/Solution.lean#L104) | Proposition 5.2 and (5.3), quantitative growth from bounds at just two endpoints. |
| [`A279609Registry.exception`](../lean/Solution.lean#L113) | Sections 1 and 6, the unique failure of strict growth of the real gap under RH. |
| [`A279609Registry.inputs`](../lean/Solution.lean#L135) | Theorem 7.1, the inputs at positions 23, 24 and 25. |
| [`A279609Registry.values`](../lean/Solution.lean#L142) | Theorem 7.1, the exact integer parts at those three positions. |
| [`A279609Registry.deficit`](../lean/Solution.lean#L149) | Theorem 7.1, the unscaled increase and the exact shortfall from doubling. |
| [`A279609Registry.first_scaled_drop`](../lean/Solution.lean#L154) | Theorem 7.1, minimality of the first scaled decrease with an arbitrary exponent offset. |
| [`A279609Registry.scaled_failure`](../lean/Solution.lean#L164) | Theorem 7.1, failure of monotonicity of the scaled sequence for every allowed starting index. |

## Calculations and indexing

The [queue proof](priority-queue.md) covers the integer comparisons in Sections 6–7 and the enumeration in Appendix A. [Heap operations](../lean/QueueHeap.lean) preserve both order and the multiset of entries. [Soundness](../lean/QueueRates.lean#L270) applies to any successful run from the initial state. [Execution](../lean/QueueCorrect.lean#L93) gives the outcome for every fuel limit. [Correctness](../lean/QueueCorrect.lean#L158) identifies every nonempty prefix product with its place in the increasing enumeration and follows the heap and divisor sum through every update. The [cross-check](../verification/queue.log) compares two actual runs, including all 6,664 choices.

Figure 1 uses [`A279609Layers.figure_slope`](../lean/Layers.lean#L207) for its slope. The [contact theorem](../lean/FigureSupport.lean#L25) proves that precisely 12 and 60 maximize the score. The [strict bound](../lean/FigureSupport.lean#L38) holds for every other integer at least 2. The [figure script](../computations/figure.py) checks the data in the drawing. The finite argument uses [`A279609Table.initial`](../lean/NumericalTable.lean#L120), [`A279609Table.terminal`](../lean/NumericalTable.lean#L134) and [`A279609Table.all_rows`](../lean/NumericalTable.lean#L172). A separate [program](../verification/verify.py) reconstructs the list of multipliers in Appendix A.

[Indexed.lean](../lean/Indexed.lean) relates positions to the increasing enumeration of all maximizers, including ties. [OEISAudit.lean](../lean/OEISAudit.lean) proves the 22 inputs and their exact floors. The [dated comparison](../computations/data/positions.csv) concerns the values displayed in the OEIS table. For the 22 fixed integers in [HistoricalRows](../lean/HistoricalRows.lean#L36), the kernel checks every signed difference, with equality at positions 1–13 and a strict underestimate at 14–22. The [snapshot check](../scripts/check_snapshot.py) links these literals to the dated bytes and the table in Section 8.

[Scaled.lean](../lean/Scaled.lean) gives the next three arguments and their exact floors. The proof of [`IndexAudit.doubles_before`](../lean/Scaled.lean#L94) checks all 23 earlier comparisons, including two equalities. The [data check](../scripts/check_positions.py) compares the paper’s 25 integers with an [independent calculation](../computations/scaled.py) and the Lean proofs. The [seven generated checks](../verification/positions.log) supplement the 176 audited declarations.
