# Attribution and reuse

## Manuscript

Chen Yanxi, *The Riemann hypothesis and the Lagarias difference on colossally abundant numbers*, first issued 11 December 2026. The [manuscript and source files](https://github.com/yxchen-leo/A279609-RH/tree/main/paper) are maintained on `main`. The manuscript, including its figure and appendix, is distributed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

## Formalization

- [Gene Ward Smith, OEIS A279609](https://oeis.org/A279609) recorded the sequence and the monotonicity conjecture. See also [A004490](https://oeis.org/A004490).
- [rantech-za](https://github.com/lefttosolve2/open-math-agents/pull/124977) contributed the Lean statement. [yxchen-leo](https://github.com/lefttosolve2/open-math-agents/pull/227278) contributed the original reduction and proofs of H1, H2 and H4. The companion file combines these sources and defines monotonicity as a proposition. The [original project](https://github.com/lefttosolve2/open-math-agents) uses the Apache License 2.0.
- [Jonas Whidden, Robin1984](https://github.com/kimihiro64/Robin1984/tree/5ce18bf3487c68d9353276ef5811057f60d17808) supplies the large-height implication of RH, a finite Robin bound starting at 7,560, existence of maximizers, bounds for the Lagarias expression and the Nicolas–Landau oscillation results. The argument in [Reverse.lean](lean/Reverse.lean) adapts the upstream Lagarias converse to an eventual upper bound with an arbitrary constant. The upstream software uses the Apache License 2.0.
- [Replay.lean](lean/Replay.lean) adapts the [Lean 4.33.1 checker](https://github.com/leanprover/lean4/blob/v4.33.1/src/LeanChecker.lean) by Kim Morrison and Sebastian Ullrich. It uses explicit module names in place of filesystem discovery. The original copyright notice is retained.

The [Apache License 2.0](lean/LICENSE-Apache-2.0.txt) is included for the software derived from those sources. The manuscript license does not replace third-party licenses. The pinned dependencies retain their respective licenses.

OpenAI Codex assisted with the mathematical arguments, Lean and Python code, and most of the English manuscript. The scope of the formal checks and the human verification disclosure appear in Section 8.

## Code and Prove2.me

The original Lean code by Chen Yanxi is distributed under the [Apache License 2.0](LICENSE). Third-party materials retain their respective licenses. The [Prove2.me adaptation](prove2me/README.md) includes an adaptation of Jonas Whidden's abundancy estimate from [CAProfile.lean](https://github.com/kimihiro64/Robin1984/blob/5ce18bf3487c68d9353276ef5811057f60d17808/Robin1984/ColossallyAbundant/CAProfile.lean). The three LeanEval estimates are imported by name. Their proofs are not redistributed here.
