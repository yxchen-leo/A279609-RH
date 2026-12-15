# From the paper to Lean

The [paper](../output/A279609.pdf) has ten numbered results and seventeen numbered equations. Each link below points to one representative declaration. Some statements share the same argument. The [complete index](../formalization.yaml) locates all 83 declarations printed by [Paper.lean](../lean/Paper.lean) in their checking order.

## Numbered results

| Paper | Content | Lean |
|---|---|---|
| [Theorem 1](../paper/sections/01-introduction.tex) | The three equivalences | [`A279609Paper.main`](../lean/Paper.lean#L95) |
| [Lemma 2](../paper/sections/02-support.tex) | A common supporting line | [`A279609PaperReview.lemma2`](../lean/PaperLemmas.lean#L20) |
| [Lemma 3](../paper/sections/02-support.tex) | Transfer from the endpoints | [`A279609PaperReview.lemma3`](../lean/PaperLemmas.lean#L40) |
| [Lemma 4](../paper/sections/03-converse.tex) | Upper bound for the harmonic expression | [`A279609PaperReview.lemma4`](../lean/PaperLemmas.lean#L71) |
| [Proposition 5](../paper/sections/03-converse.tex) | Negative excursions if RH fails | [`A279609Converse.proposition5`](../lean/Oscillation.lean#L107) |
| [Lemma 6](../paper/sections/04-exponent.tex) | A large prime power dividing the endpoint | [`CA279609.large_prime_power`](../lean/A279609.lean#L432) |
| [Corollary 7](../paper/sections/04-exponent.tex) | Bound for a supporting parameter | [`A279609PaperReview.corollary7`](../lean/PaperLemmas.lean#L124) |
| [Lemma 8](../paper/sections/05-derivatives.tex) | A strict derivative bound | [`A279609PaperReview.lemma8`](../lean/PaperLemmas.lean#L137) |
| [Proposition 9](../paper/sections/05-derivatives.tex) | Growth on a high consecutive pair | [`A279609Growth.equation12`](../lean/Growth.lean#L91) |
| [Lemma 10](../paper/sections/06-finite.tex) | Finite enumeration and the unique decrease | [`A279609Finite.lemma10`](../lean/Finite.lean#L85) |

Theorem 1 has a second assembly in [`A279609Equivalence.main`](../lean/Equivalence.lean#L48). The independent [Palomar statement](../lean/Challenge.lean) and the [registry proof](../lean/Solution.lean) compare the entire conjunction. The other results are checked in the development.

For Lemma 3, [`A279609PaperReview.lemma3_integer`](../lean/PaperLemmas.lean#L56) gives the integer version. The converse uses [`A279609Analytic.transfer_oscillation`](../lean/Analytic.lean#L138) and [`A279609Paper.unbounded_of_excursions`](../lean/Paper.lean#L60). For Proposition 9, the [endpoint lemma](../lean/Growth.lean) requires the two endpoint bounds. The public theorem for (12) takes a uniform Robin hypothesis and applies it at those endpoints. See [`A279609Finite.unique_drop`](../lean/Finite.lean#L110) for the statement about the only drop in the real difference under RH.

## Equations

| Paper | Content | Lean |
|---|---|---|
| [(1)](../paper/sections/01-introduction.tex) | Floor identity | [`A279609Certificate.floor_realGap`](../lean/A279609.lean#L1245) |
| [(2)](../paper/sections/01-introduction.tex) | Maximizers including ties | [`CA279609.ca_iff`](../lean/A279609.lean#L178) |
| [(3)](../paper/sections/02-support.tex) | Support at both endpoints | [`A279609PaperReview.lemma2`](../lean/PaperLemmas.lean#L20) |
| [(4)](../paper/sections/03-converse.tex) | Robin bound under RH | [`A279609Robin.equation4`](../lean/RobinProof.lean#L57) |
| [(5)](../paper/sections/03-converse.tex) | Oscillation if RH fails | [`A279609Robin.equation5`](../lean/RobinProof.lean#L74) |
| [(6)](../paper/sections/03-converse.tex) | Harmonic remainder | [`A279609Intervals.equation6`](../lean/Intervals.lean#L74) |
| [(7)](../paper/sections/04-exponent.tex) | Prime-power growth rates | [`A279609Layers.equation7`](../lean/Layers.lean#L15) |
| [(8)](../paper/sections/04-exponent.tex) | Expansion by prime layers | [`A279609Layers.equation8`](../lean/Layers.lean#L56) |
| [(9)](../paper/sections/04-exponent.tex) | Exponent estimate | [`A279609PaperReview.corollary7`](../lean/PaperLemmas.lean#L124) |
| [(10)](../paper/sections/05-derivatives.tex) | Derivative of the harmonic interpolation | [`A279609Details.hprime`](../lean/Details.lean#L62) |
| [(11)](../paper/sections/05-derivatives.tex) | Strict lower bound for the derivative | [`A279609PaperReview.lemma8`](../lean/PaperLemmas.lean#L137) |
| [(12)](../paper/sections/05-derivatives.tex) | Growth estimate | [`A279609Growth.equation12`](../lean/Growth.lean#L91) |
| [(13)](../paper/sections/06-finite.tex) | Terminal logarithms | [`A279609Numbers.endpoint_log`](../lean/Numbers.lean#L56) |
| [(14)](../paper/sections/06-finite.tex) | Next growth rate | [`A279609Certificate.rate_formula`](../lean/A279609.lean#L869) |
| [(15)](../paper/sections/06-finite.tex) | Separation test | [`A279609Path.interval_test`](../lean/SupportPath.lean#L34) |
| [(16)](../paper/sections/07-intervals.tex) | Logarithmic series remainder | [`A279609Intervals.equation16`](../lean/Intervals.lean#L43) |
| [(17)](../paper/sections/07-intervals.tex) | Normalized difference | [`A279609Certificate.normalized_formula`](../lean/A279609.lean#L1279) |

## Numerical checks and their scope

Figure 1 uses [`A279609Layers.figure_slope`](../lean/Layers.lean#L207) for the slope. The [figure script](../computations/figure.py) regenerates the drawing. The finite proof uses [`A279609Table.initial`](../lean/NumericalTable.lean#L120), [`A279609Table.terminal`](../lean/NumericalTable.lean#L134) and [`A279609Table.all_rows`](../lean/NumericalTable.lean#L172). The [appendix program](../verification/verify.py) is checked independently against the multipliers. The [first-page data note](../computations/data/positions.csv) compares the first 22 positions to the December 2026 OEIS table. The proof treats the external data as a dated observation.

## Section 1 and the first 22 values

The supplementary [indexing argument](../computations/lean/Indexed.lean) starts at index 0, the first position in the paper. [OEISAudit.lean](../computations/lean/OEISAudit.lean) proves `IndexAudit.actualInputs`, `IndexAudit.rank14`, `IndexAudit.termAt14` and `IndexAudit.first22`. Its proof uses [rational enclosures](../computations/lean/TableAudit.lean). The [comparison script](../scripts/check_positions.py) asks Lean to check those formulas against the CSV and the values reconstructed from its last column. The [supplementary log](../verification/positions.log) is separate from the 83 declarations selected by `Paper.lean`.
