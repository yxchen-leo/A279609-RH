# Reproducing the Palomar submission

The statement in [Challenge.lean](Challenge.lean) uses only Mathlib. It compares
the terms at all pairs of colossally abundant integers, including tied
maximizers. The eventual condition quantifies over a single natural-number
threshold. The lower bound is a real number independent of the argument.
The theorem concludes three equivalences with Mathlib's
`RiemannHypothesis`. It leaves RH open.

[Solution.lean](Solution.lean) has the same mathematical interface. Its proof
applies the floor translation identity and [A279609Paper.main](Paper.lean).
It never imports the Challenge. The one deliberate `sorry` in the Challenge
is part of the Comparator specification. The Solution and every proof it
uses must be free of placeholders. The portable result is
`A279609Registry.criteria`. The [Comparator configuration](comparator.json)
lists that theorem and the three standard Lean axioms.

## Proof and coverage

Under RH, Robin's bound gives the growth estimate for consecutive large
maximizers. The integer certificate in the small range includes the exceptional
step from 6 to 12. The real gap drops there, but both floors are zero.
Eventual nondecrease implies a uniform lower bound. In the converse,
the Nicolas–Landau oscillation rules out that bound under failure of RH.
The proof does not assume a strict Robin inequality as an extra axiom.

The comparison covers Theorem 1.1 of the [paper](../paper/main.tex).
The Palomar submission used the earlier number, Theorem 1. The
[numbering table](../docs/theorem-map.md) pairs the two editions.
The supporting lemmas and numerical checks are compiled as part of
`Paper`. They are not individual Comparator targets. The [manuscript](../paper/A279609.pdf)
is maintained on [main](https://github.com/yxchen-leo/A279609-RH/tree/main/paper). Both
[Lean 4.35.0](https://github.com/yxchen-leo/A279609-RH/tree/main/lean) and
[Lean 4.33.1](https://github.com/yxchen-leo/A279609-RH/tree/684a7afcbaf3cdcb6c90878c0b9fcc74439cb873/lean) include the full
proof in manuscript order. Use the toolchain, manifest and build directory of
the selected version. Each project builds independently.

The paper, its Python appendix, the comparison between formal and informal
statements, and the novelty of the result are outside the kernel check.

## Toolchain and sources

The project uses Lean 4.35.0 and the matching
[Mathlib release](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679).
The [manifest](lake-manifest.json) fixes all external commits.
From the `lean` directory run the following commands.

```sh
lake exe cache get
lake build +Challenge:olean +Solution:olean
lake env lean Solution.lean
```

The first command is optional. For a machine with limited RAM set
`LEAN_NUM_THREADS` to a small number. See [README.txt](README.txt)
for the detailed manuscript map and replay commands. From the repository
root, `python -I verification/check.py` checks the archived file digests and
regenerates the finite certificate independently.

## Adapted libraries

The earlier project depended on Lean 4.33.1 packages. This version includes
the relevant source modules from two Apache-2.0 projects so the whole proof
can be elaborated under one toolchain. Files retain the upstream paths below
`lean/` and identify their source revision. A file's upstream path is the
path relative to `lean/`.

- [Jonas Whidden and contributors, Robin1984](https://github.com/kimihiro64/Robin1984/tree/5ce18bf3487c68d9353276ef5811057f60d17808)
  supplies the Robin bound at large height, initial finite bounds, estimates
  for colossally abundant numbers, the Lagarias estimates and the
  Nicolas–Landau argument.
- [PrimeNumberTheoremAnd contributors, the fork used by Robin1984](https://github.com/kimihiro64/PrimeNumberTheoremAnd/tree/f8f58c749d6cde8a641348fcd5e4702993651cd6)
  supplies analytic results including the medium prime number theorem,
  the Mertens estimates and the factorization of the completed zeta function.
  The source headers identify the original contributors.

This port uses explicit module interfaces, updates imports and adapts proofs
to the 4.35 APIs for logarithmic derivatives, infinite products, floor
functions, analytic continuation and measure theory. It omits blueprint
annotations and unused material. In particular the extract of
`RosserSchoenfeldPrime` ends after equation (4.19), before later unrelated
bounds. The rectangle argument adds the eight proved equalities directly and
uses `abel`. No omitted declaration is supplied as an assumption. See
[NOTICE](../NOTICE.md) for further attribution.

## Authorship and review

Chen Yanxi directed the project. OpenAI Codex developed the mathematical
arguments, wrote and tested the code, drafted most of the paper and
performed this port. As reported in [Section 8](../paper/sections/08-formalization.tex),
Chen Yanxi has checked and understood part of the manuscript. The rest
has not undergone human mathematical verification. No independent peer
review is claimed.
A successful automated check only concerns the formal declarations it tests.
