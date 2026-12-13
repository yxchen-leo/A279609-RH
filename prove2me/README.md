# A279609 on Prove2.me

[Public theorem](https://prove2.me/theorems/02167da3-d204-57b3-abdf-0ce4c6049e46) · [Proof dependencies](https://prove2.me/theorems/02167da3-d204-57b3-abdf-0ce4c6049e46?view=graph) · [Theorem 1 in the paper](https://github.com/yxchen-leo/A279609-RH/blob/main/paper/A279609.pdf) · [中文说明](../README.zh-CN.md)

Prove2.me verified `A279609Equivalence.main` on 13 December 2026. The proof submission received `ACCEPTED` and the public theorem has status `Proved`. The theorem gives three equivalences with Mathlib’s Riemann hypothesis. The check covers this theorem, including every tied maximizer. It does not decide RH or certify the rest of the paper.

The theorem’s source field and the proof explanation link to the [Lean 4.33.1 branch](https://github.com/yxchen-leo/A279609-RH/tree/lean4.33.1). The `lean/` directory contains the full proof. The files in `prove2me/` reproduce the accepted submission using that development.

## Reproduce the submission

Use Lean 4.33.1 with [Mathlib at 0df444a3](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). Run the following from the repository root with Python 3.10 or later.

```sh
python -I prove2me/build.py
python -I prove2me/build.py --output solution.lean
```

The first command reconstructs the exact submitted bytes in memory and checks their SHA-256 digest. The second also writes them to a new file, refusing to overwrite an existing file. No network access, account or token is needed for either command. The accepted file includes a comment with the original GitHub commit URL. The builder preserves that comment to match the accepted bytes. It reads only local files.

| Submission property | Value |
| --- | --- |
| Theorem ID | `02167da3-d204-57b3-abdf-0ce4c6049e46` |
| Proof ID | `577fc0c3-b9a0-4c04-883c-02ee6419ba96` |
| File size | 329,215 bytes, UTF-8 with LF line endings |
| SHA-256 | `5451d982c633af5a4d8aa486e415dc53b6b466fa3792e84c921fc5c8d797f0f0` |

The generated file uses three `Theorems.Thm_…` imports provided by Prove2.me. These modules are outside the local Lake project. Use the following independent Lean checks for a local build.

## Check the mathematics locally

From the repository root, enter the pinned [Lean project](../lean). The Mathlib cache download is optional.

```sh
cd lean
lake exe cache get
lake build +Equivalence:olean
lake env lean ../prove2me/Statement.lean
lake env lean ../prove2me/Bridge.lean
```

[Statement.lean](Statement.lean) proves the exact submitted statement using the original [equivalence proof](../lean/Equivalence.lean). Taking the floor commutes with subtracting the integer divisor sum. This identifies the submitted formula with the one used in the manuscript development.

[Bridge.lean](Bridge.lean) proves the reduction with the following three estimates as explicit arguments. It also proves existence of the maximizers. Both standalone checks report only `propext`, `Classical.choice` and `Quot.sound`.

| Input to the reduction | Prove2.me theorem in `LeanEval.NumberTheory` |
| --- | --- |
| Weak Robin upper bound under RH from 5,041 onward | [lagarias_robin_upper_bound](https://prove2.me/theorems/478d7311-75ad-4f05-a938-96500d7fff45) |
| Harmonic upper bound from 20 onward | [lagarias_harmonic_upper_bound](https://prove2.me/theorems/f4378e6c-7e98-4dc2-b6a3-317524fd5feb) |
| Robin oscillation if RH fails | [lagarias_robin_oscillation](https://prove2.me/theorems/82d05676-a09d-4ce7-aaba-8ff73c958484) |

The [builder](build.py) combines the verified prefix and growth argument from [A279609.lean](../lean/A279609.lean) with the [transfer lemma](../lean/ReverseCore.lean), the [uniform bound](../lean/ReverseBound.lean) and the bridge. It then applies the three library theorems. The stronger harmonic estimate with coefficient 7 implies the bound with coefficient 24 used in the transfer proof. The independent manuscript project uses the pinned Robin1984 development instead of the three platform imports.

For attribution and the role of Codex, see [NOTICE](../NOTICE.md). The Lean code is distributed under [Apache-2.0](../LICENSE).
