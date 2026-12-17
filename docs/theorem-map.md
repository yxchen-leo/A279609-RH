# From the paper to Lean

The [paper](../output/A279609.pdf) has ten numbered results and seventeen numbered equations. Each link below points to one representative declaration. Some statements share the same argument. The [complete index](../formalization.yaml) locates all 83 declarations printed by [Paper.lean](../lean/Paper.lean) in their checking order.

This edition numbers results and equations within each section. The second column uses the earlier numbering in [Hexagon v5](https://hexagonmath.org/2612.01228v5). Lean identifiers, source comments and the archived Palomar statement keep their original numbering. For example, `A279609Growth.equation12` proves (5.3).

## Numbered results

| This edition | Through v5 | Content | Lean |
|---|---|---|---|
| [Theorem 1.1](../paper/sections/01-introduction.tex) | Theorem 1 | The three equivalences | [`A279609Paper.main`](../lean/Paper.lean#L95) |
| [Lemma 2.1](../paper/sections/02-support.tex) | Lemma 2 | A common supporting line | [`A279609PaperReview.lemma2`](../lean/PaperLemmas.lean#L20) |
| [Lemma 2.2](../paper/sections/02-support.tex) | Lemma 3 | Transfer from the endpoints | [`A279609PaperReview.lemma3`](../lean/PaperLemmas.lean#L40) |
| [Lemma 3.1](../paper/sections/03-converse.tex) | Lemma 4 | Upper bound for the harmonic expression | [`A279609PaperReview.lemma4`](../lean/PaperLemmas.lean#L71) |
| [Proposition 3.2](../paper/sections/03-converse.tex) | Proposition 5 | Negative excursions if RH fails | [`A279609Converse.proposition5`](../lean/Oscillation.lean#L107) |
| [Lemma 4.1](../paper/sections/04-exponent.tex) | Lemma 6 | A large prime power dividing the endpoint | [`CA279609.large_prime_power`](../lean/A279609.lean#L432) |
| [Corollary 4.2](../paper/sections/04-exponent.tex) | Corollary 7 | Bound for a supporting parameter | [`A279609PaperReview.corollary7`](../lean/PaperLemmas.lean#L124) |
| [Lemma 5.1](../paper/sections/05-derivatives.tex) | Lemma 8 | A strict derivative bound | [`A279609PaperReview.lemma8`](../lean/PaperLemmas.lean#L137) |
| [Proposition 5.2](../paper/sections/05-derivatives.tex) | Proposition 9 | Growth on a high consecutive pair | [`A279609Growth.equation12`](../lean/Growth.lean#L91) |
| [Lemma 6.1](../paper/sections/06-finite.tex) | Lemma 10 | Finite enumeration and the unique decrease | [`A279609Finite.lemma10`](../lean/Finite.lean#L85) |

Theorem 1.1 has a second assembly in [`A279609Equivalence.main`](../lean/Equivalence.lean#L48). The independent [Palomar statement](../lean/Challenge.lean) and the [registry proof](../lean/Solution.lean) compare the entire conjunction. The other results are checked in the development.

For Lemma 2.2, [`A279609PaperReview.lemma3_integer`](../lean/PaperLemmas.lean#L56) gives the integer version. The converse uses [`A279609Analytic.transfer_oscillation`](../lean/Analytic.lean#L138) and [`A279609Paper.unbounded_of_excursions`](../lean/Paper.lean#L60). For Proposition 5.2, the [endpoint lemma](../lean/Growth.lean) requires the two endpoint bounds. The public theorem for (5.3) takes a uniform Robin hypothesis and applies it at those endpoints. See [`A279609Finite.unique_drop`](../lean/Finite.lean#L110) for the statement about the only drop in the real difference under RH.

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
| [(5.3)](../paper/sections/05-derivatives.tex) | (12) | Growth estimate | [`A279609Growth.equation12`](../lean/Growth.lean#L91) |
| [(6.1)](../paper/sections/06-finite.tex) | (13) | Terminal logarithms | [`A279609Numbers.endpoint_log`](../lean/Numbers.lean#L56) |
| [(6.2)](../paper/sections/06-finite.tex) | (14) | Next growth rate | [`A279609Certificate.rate_formula`](../lean/A279609.lean#L869) |
| [(6.3)](../paper/sections/06-finite.tex) | (15) | Separation test | [`A279609Path.interval_test`](../lean/SupportPath.lean#L34) |
| [(7.1)](../paper/sections/07-intervals.tex) | (16) | Logarithmic series remainder | [`A279609Intervals.equation16`](../lean/Intervals.lean#L43) |
| [(7.2)](../paper/sections/07-intervals.tex) | (17) | Normalized difference | [`A279609Certificate.normalized_formula`](../lean/A279609.lean#L1279) |

## Numerical checks and their scope

Figure 1 uses [`A279609Layers.figure_slope`](../lean/Layers.lean#L207) for the slope. The [figure script](../computations/figure.py) regenerates the drawing. The finite proof uses [`A279609Table.initial`](../lean/NumericalTable.lean#L120), [`A279609Table.terminal`](../lean/NumericalTable.lean#L134) and [`A279609Table.all_rows`](../lean/NumericalTable.lean#L172). The [appendix program](../verification/verify.py) is checked independently against the multipliers. The [first-page data note](../computations/data/positions.csv) compares the first 22 positions to the December 2026 OEIS table. The proof treats the external data as a dated observation.

## Section 1 and the first 22 values

The supplementary [indexing argument](../computations/lean/Indexed.lean) starts at index 0, the first position in the paper. [OEISAudit.lean](../computations/lean/OEISAudit.lean) proves `IndexAudit.actualInputs`, `IndexAudit.rank14`, `IndexAudit.termAt14` and `IndexAudit.first22`. Its proof uses [rational enclosures](../computations/lean/TableAudit.lean). The [comparison script](../scripts/check_positions.py) asks Lean to check those formulas against the CSV and the values reconstructed from its last column. The [supplementary log](../verification/positions.log) is separate from the 83 declarations selected by `Paper.lean`.
