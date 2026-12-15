# Contributions and use of AI

Chen Yanxi is the sole named contributor to this preprint and maintains the accompanying repository. The manuscript was prepared with OpenAI Codex. Codex helped develop the arguments, generate and test the Lean and Python code, and write most of the English text. The author reported no human mathematical verification of the manuscript at deposit. Automated checks do not change that disclosure.

## Prior work

- Gene Ward Smith posed the question in [OEIS A279609](https://oeis.org/A279609). The [table comparison](../computations/README.md) describes the discrepancy observed on 15 December 2026. It does not establish how the original numbers were computed.
- [The bibliography](../paper/references.tex) gives the mathematical sources. The [Left to Solve statement](https://lefttosolve.com/p/oeis-a279609/) and [the contribution under yxchen-leo](https://github.com/lefttosolve2/open-math-agents/pull/227278) are discussed in [Section 8](../paper/sections/08-formalization.tex).
- [NOTICE.md](../NOTICE.md) credits the upstream formalizations, including the Robin1984 and PrimeNumberTheoremAnd developments, and the Lean checker. The [porting notes](../lean/PORTING.md) identify the changes made for this toolchain.

## Citation and reuse

Use [CITATION.cff](../CITATION.cff) or [citation.bib](../citation.bib) to cite the preprint. The manuscript, figure and appendix are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The original Lean proof code is available under [Apache-2.0](../LICENSE). Third-party software retains the terms in its original notices.

When reporting a discrepancy, include the manuscript version, theorem or equation number and the relevant source file. For a build failure, include the toolchain version, command and first error. Keep account details and local credentials out of reports.
