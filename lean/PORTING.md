# Scope and provenance of the Lean project

The [original Palomar entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-14-000023&version=1) records the [conjunction](https://github.com/yxchen-leo/A279609-RH/blob/0d578ed0f8abbd0e4b092d33cd9597bcd878ac56/lean/Challenge.lean) of the three equivalences in Theorem 1.1. The comparison described below is for the present Lean snapshot. Its twelve further targets are outside the original entry.

[Challenge.lean](Challenge.lean) uses Mathlib alone. Each of the thirteen statements has a deliberate `sorry` in the specification. [Solution.lean](Solution.lean) never imports the specification. It uses the integer translation law for the floor to identify the two formulas for each term. The [comparison configuration](comparator.json) lists the thirteen target names in order and the three permitted axioms.

## Proof and coverage

The all-pairs statement allows every pair of colossally abundant integers in increasing order, including tied maximizers. [Indexed.lean](Indexed.lean) constructs the enumeration from finite sums. The eventual condition quantifies over one natural-number threshold. The lower bound for the real gap is uniform in the argument. Each condition is equivalent to Mathlib’s `RiemannHypothesis`.

Under RH the proof obtains Robin’s inequality at both endpoints of each sufficiently large pair. In the finite range the step from 6 to 12 decreases the real gap but leaves both floors at zero. Eventual nondecrease gives a uniform lower bound for the gap. Under failure of RH, the Nicolas–Landau oscillation rules out that bound. [Scaled.lean](Scaled.lean) proves the equivalence of the non-strict Robin condition H3 with RH. No extra axiom supplies H3.

The scaled comparison uses rational numbers and quantifies over every exponent offset. For the sequence starting at position 1, its first decrease has Lean index 23. More generally, dropping `start` initial terms with `start ≤ 23` makes it index `23 - start`. This range keeps both terms of the counterexample. The ordinary unscaled criterion allows deletion of *any* finite prefix.

See the [numbering table](https://github.com/yxchen-leo/A279609-RH/blob/3d02388e5425b7304b047733e0febdd7c00f11d2/docs/theorem-map.md), the [manuscript](https://github.com/yxchen-leo/A279609-RH/blob/3d02388e5425b7304b047733e0febdd7c00f11d2/output/A279609.pdf) and the [scope metadata](../formalization.yaml). The 204 proof modules include the arithmetic, indexing and [priority queue](https://github.com/yxchen-leo/A279609-RH/blob/3d02388e5425b7304b047733e0febdd7c00f11d2/docs/priority-queue.md) proofs. This snapshot covers both contacts in the figure. The separate check of 22 historical values stays in the companion repository. File provenance, rendering, Python execution and novelty lie outside the kernel check. The [Lean 4.33.1 archive](https://github.com/yxchen-leo/A279609-RH/tree/684a7afcbaf3cdcb6c90878c0b9fcc74439cb873/lean) concerns the earlier equivalences. Keep separate toolchains and build directories.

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
`LEAN_NUM_THREADS` to a small number. See [README.txt](https://github.com/yxchen-leo/A279609-RH/blob/3d02388e5425b7304b047733e0febdd7c00f11d2/lean/README.txt)
for the detailed manuscript map and replay commands. For a full replay and the separate arithmetic checks, run
`python -I scripts/verify_all.py --lean-only` in the linked companion
repository at the manuscript revision. That repository also includes the
separate module for the comparison with the historical values.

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
performed this port. As reported in [Section 8](https://github.com/yxchen-leo/A279609-RH/blob/3d02388e5425b7304b047733e0febdd7c00f11d2/paper/sections/08-formalization.tex),
Chen Yanxi has checked and understood part of the manuscript. The rest
has not undergone human mathematical verification. No independent peer
review is claimed.
A successful automated check only concerns the formal declarations it tests.
