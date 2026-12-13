import Equivalence

/-!
An independent check of the exact type submitted to Prove2.me.
This proof uses the original project with no platform imports.
-/

theorem A279609Port.original :
    let isCA : ℕ → Prop := fun n =>
      1 < n ∧ ∃ ε : ℝ, 0 < ε ∧ ∀ k : ℕ, 1 < k →
        (ArithmeticFunction.sigma 1 k : ℝ) / (k : ℝ) ^ (1 + ε) ≤
          (ArithmeticFunction.sigma 1 n : ℝ) / (n : ℝ) ^ (1 + ε)
    let gap : ℕ → ℝ := fun n =>
      (harmonic n : ℝ) + Real.exp (harmonic n : ℝ) * Real.log (harmonic n : ℝ) -
        (ArithmeticFunction.sigma 1 n : ℝ)
    (RiemannHypothesis ↔
      ∀ m n : ℕ, isCA m → isCA n → m < n → ⌊gap m⌋ ≤ ⌊gap n⌋) ∧
    (RiemannHypothesis ↔
      ∃ N : ℕ, ∀ m n : ℕ, N ≤ m → isCA m → isCA n → m < n → ⌊gap m⌋ ≤ ⌊gap n⌋) ∧
    (RiemannHypothesis ↔ ∃ L : ℝ, ∀ n : ℕ, isCA n → L ≤ gap n) := by
  simp only [Int.floor_sub_natCast]
  exact A279609Equivalence.main

#print axioms A279609Port.original
