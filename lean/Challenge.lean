module

public import Mathlib.NumberTheory.ArithmeticFunction.Misc
public import Mathlib.NumberTheory.Harmonic.Defs
public import Mathlib.NumberTheory.LSeries.RiemannZeta

/-!
# Three criteria for the Riemann hypothesis on colossally abundant numbers

For a colossally abundant integer n, subtract its divisor sum from the
Lagarias expression H(n) + exp(H(n)) log(H(n)), obtaining a real gap D(n).
Its floor gives the term of OEIS A279609 indexed by n in increasing order
of the colossally abundant numbers. All ties in the maximizing condition
are included. This is Theorem 1 of Chen Yanxi's accompanying manuscript.

Each of the three conditions below is equivalent to Mathlib's Riemann
hypothesis. The theorem leaves the truth of the Riemann hypothesis open.
Only the declaration in this specification has an intentional hole.
The proof is in the separate Solution module.
-/

@[expose] public section

namespace A279609Registry

open ArithmeticFunction (sigma)
open Real

/-- A colossally abundant integer, with a positive real parameter and
comparison against every integer greater than one. -/
def IsCA (n : ℕ) : Prop :=
  1 < n ∧ ∃ ε : ℝ, 0 < ε ∧ ∀ k : ℕ, 1 < k →
    (sigma 1 k : ℝ) / (k : ℝ) ^ (1 + ε) ≤
      (sigma 1 n : ℝ) / (n : ℝ) ^ (1 + ε)

/-- The real-valued difference between the Lagarias expression and the divisor sum. -/
noncomputable def gap (n : ℕ) : ℝ :=
  (harmonic n : ℝ) + exp (harmonic n : ℝ) * log (harmonic n : ℝ) - (sigma 1 n : ℝ)

/-- The integer term of A279609 at a colossally abundant argument. -/
noncomputable def term (n : ℕ) : ℤ := ⌊gap n⌋

/-- The three criteria are nondecrease of all terms, eventual nondecrease
of the terms, and a uniform lower bound for the real gaps, respectively. -/
theorem criteria :
    (RiemannHypothesis ↔
      ∀ m n : ℕ, IsCA m → IsCA n → m < n → term m ≤ term n) ∧
    (RiemannHypothesis ↔
      ∃ N : ℕ, ∀ m n : ℕ, N ≤ m → IsCA m → IsCA n → m < n → term m ≤ term n) ∧
    (RiemannHypothesis ↔ ∃ L : ℝ, ∀ n : ℕ, IsCA n → L ≤ gap n) := by
  sorry

end A279609Registry
