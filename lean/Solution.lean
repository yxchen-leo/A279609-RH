module

public import Paper

/-!
# A279609 and the Riemann hypothesis

The declarations below use the independent mathematical formulation in
Challenge.lean. The floor identity converts the integer terms to the OEIS
convention used in the proof of the manuscript.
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
  simp only [term, gap, Int.floor_sub_natCast]
  exact A279609Paper.main

end A279609Registry

#print axioms A279609Registry.criteria
