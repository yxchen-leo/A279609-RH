# Attribution and reuse

## Manuscript

Chen Yanxi, *The Riemann hypothesis and the Lagarias difference on colossally abundant numbers*, first issued 11 December 2026, revised 15 December 2026. The manuscript, including its figure and appendix, is distributed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

## Formalization

- [Gene Ward Smith, OEIS A279609](https://oeis.org/A279609) recorded the sequence and the monotonicity conjecture. See also [A004490](https://oeis.org/A004490).
- [rantech-za](https://github.com/lefttosolve2/open-math-agents/pull/124977) contributed the Lean statement. [yxchen-leo](https://github.com/lefttosolve2/open-math-agents/pull/227278) contributed the original reduction and proofs of H1, H2 and H4. The companion file combines these sources and defines monotonicity as a proposition. The [original project](https://github.com/lefttosolve2/open-math-agents) uses the Apache License 2.0.
- [Jonas Whidden, Robin1984](https://github.com/kimihiro64/Robin1984/tree/5ce18bf3487c68d9353276ef5811057f60d17808) supplies the large-height implication of RH, a finite Robin bound starting at 7,560, existence of maximizers, bounds for the Lagarias expression and the Nicolas–Landau oscillation results. The argument in [Reverse.lean](lean/Reverse.lean) adapts the upstream Lagarias converse to an eventual upper bound with an arbitrary constant. The upstream software uses the Apache License 2.0.
- [PrimeNumberTheoremAnd contributors](https://github.com/kimihiro64/PrimeNumberTheoremAnd/tree/f8f58c749d6cde8a641348fcd5e4702993651cd6) supplied the analytic number theory development used by Robin1984. The [ported sources](lean/PrimeNumberTheoremAnd) and [Robin1984 subset](lean/Robin1984) are distributed under Apache-2.0. Original notices are retained. The [porting notes](lean/PORTING.md) describe the changes.
- [Replay.lean](lean/Replay.lean) adapts the [Lean 4.33.1 checker](https://github.com/leanprover/lean4/blob/v4.33.1/src/LeanChecker.lean) by Kim Morrison and Sebastian Ullrich. It uses explicit module names in place of filesystem discovery. The original copyright notice is retained. The [group replay driver](scripts/GroupReplay.lean) adapts the same checker to replay local modules in dependency order on Lean 4.35.0.

The original Lean proof code by Chen Yanxi is released under the [Apache License 2.0](LICENSE). A copy is also included with the [Lean sources](lean/LICENSE-Apache-2.0.txt). The adapted Lean sources retain their original notices and Apache-2.0 terms. The manuscript, including its figure and appendix, remains under CC BY 4.0. Third-party materials and dependencies retain their respective licenses.

OpenAI Codex assisted with the mathematical arguments, Lean and Python code, and most of the English manuscript. The scope of the formal checks and the human verification disclosure appear in Section 8.
