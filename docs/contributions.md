# Contributions and use of AI

Chen Yanxi is the sole named contributor to this preprint and maintains the accompanying repository. The manuscript was prepared with OpenAI Codex. Codex helped develop the arguments, generate and test the Lean and Python code, and write most of the English text. Chen Yanxi reports having checked and understood part of the manuscript. The remaining parts have not undergone human mathematical verification. For the December 21 revision, OpenAI Codex (`gpt-6.3-astra`) also assisted with the counterexample, the equivalence involving H3, the additional Lean proofs and the revision of the manuscript. The original disclosure did not identify a model variant. No independent peer review or priority determination is claimed. This updates the disclosure in [v5](https://hexagonmath.org/2612.01228v5).

## Prior work

- Gene Ward Smith posed the question in [OEIS A279609](https://oeis.org/A279609). The [table comparison](../computations/README.md) describes the discrepancy observed on 15 December 2026 and checked again on 21 December. It does not establish how the original numbers were computed.
- [The bibliography](../paper/references.tex) lists the mathematical sources. [Section 8](../paper/sections/08-formalization.tex) describes the [Left to Solve statement](https://github.com/lefttosolve2/open-math-agents/pull/124977). Chen Yanxi (`yxchen-leo`) contributed the [reduction](https://github.com/lefttosolve2/open-math-agents/pull/227278) and the separate proofs of [H1](https://github.com/lefttosolve2/open-math-agents/pull/262051), [H2](https://github.com/lefttosolve2/open-math-agents/pull/262049) and [H4](https://github.com/lefttosolve2/open-math-agents/pull/262048). The reduction still needs [H3](https://lefttosolve.com/p/oeis-a279609.R1.H3/), whose non-strict Robin bound is equivalent to RH. The pairwise catalogue question uses the unscaled floors. The answer to the question about dividing by powers of two concerns a separate suggestion in the OEIS comments.
- [NOTICE.md](../NOTICE.md) credits the upstream formalizations, including the Robin1984 and PrimeNumberTheoremAnd developments, and the Lean checker. The [porting notes](../lean/PORTING.md) identify the changes made for this toolchain.

## Citation and reuse

Use [CITATION.cff](../CITATION.cff) or [citation.bib](../citation.bib) to cite the preprint. Chen Yanxi reserves all rights in this edition of the paper, its TeX sources and its PDF. Earlier [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) grants remain valid. The software uses [Apache-2.0](../LICENSE). See the [notice](../NOTICE.md) for the scope of each license and third-party attribution.

When reporting a discrepancy, include the manuscript version, theorem or equation number and the relevant source file. For a build failure, include the toolchain version, command and first error. Keep account details and local credentials out of reports.
