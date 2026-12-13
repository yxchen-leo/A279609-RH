import ReverseBound

/-!
A proof of the three equivalences from the analytic estimates used on Prove2.me.
The input estimates are explicit hypotheses of criteriaFromEstimates.
See README.md for their statements, sources and verification records.
-/

namespace A279609Port

open Real Filter CA279609 OMA.S_oeis_a279609 A279609Converse
open ArithmeticFunction (sigma)

-- Adapted from Robin1984, ColossallyAbundant/CAProfile.lean (Apache-2.0).
/-- The abundancy ratio is bounded by the harmonic sum over `1, ..., n`:
`sigma(n) / n = sum_{d|n} 1/d <= H_n`. -/
theorem abundancy_le_harmonic {n : Nat} (hn : 0 < n) :
    (ArithmeticFunction.sigma 1 n : ℝ) / n ≤ (harmonic n : Real) := by
  rw [ArithmeticFunction.sigma_eq_sum_div]
  have hnR : (0 : Real) < (n : Real) := by exact_mod_cast hn
  calc
    ((∑ d ∈ n.divisors, (n / d) ^ 1 : Nat) : Real) / (n : Real)
        = (∑ d ∈ n.divisors, ((n / d : Nat) : Real)) / (n : Real) := by
      simp
    _ = ∑ d ∈ n.divisors, (((n / d : Nat) : Real) / (n : Real)) := by
      rw [Finset.sum_div]
    _ = ∑ d ∈ n.divisors, ((d : Real)⁻¹) := by
      apply Finset.sum_congr rfl
      intro d hd
      have hdvd : d ∣ n := Nat.dvd_of_mem_divisors hd
      have hdpos : 0 < d := Nat.pos_of_mem_divisors hd
      have hdR : (d : Real) ≠ 0 := by exact_mod_cast (ne_of_gt hdpos)
      have hmulNat : d * (n / d) = n := Nat.mul_div_cancel' hdvd
      have hmulReal :
          (d : Real) * ((n / d : Nat) : Real) = (n : Real) := by
        exact_mod_cast hmulNat
      field_simp [hdR, ne_of_gt hnR]
      nlinarith
    _ ≤ ∑ d ∈ Finset.Icc 1 n, ((d : Real)⁻¹) := by
      apply Finset.sum_le_sum_of_subset_of_nonneg
      · intro d hd
        exact Finset.mem_Icc.mpr
          ⟨Nat.pos_of_mem_divisors hd, Nat.divisor_le hd⟩
      · intro d _hdIcc _hdNot
        exact inv_nonneg.mpr (by positivity)
    _ = (harmonic n : Real) := by
      simp only [harmonic_eq_sum_Icc, Rat.cast_sum, Rat.cast_inv,
        Rat.cast_natCast]

/-- A positive exponent forces the objective to tend to zero. -/
theorem maximizers : HaveMax := by
  intro e he
  let g (k : ℕ) : ℝ := (sigma 1 k : ℝ) / (k : ℝ) ^ (1+e)
  have h2 : 0 < g 2 := by unfold g; positivity
  have hp : Tendsto (fun n : ℕ => (n : ℝ)^(-e)) atTop (nhds 0) :=
    (tendsto_rpow_neg_atTop he).comp tendsto_natCast_atTop_atTop
  have hl : Tendsto (fun n : ℕ => log n / (n : ℝ)^e) atTop (nhds 0) :=
    (isLittleO_log_rpow_atTop he).tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop
  obtain ⟨N,hN⟩ := eventually_atTop.1
    ((hp.add hl).eventually (gt_mem_nhds (show (0:ℝ)+0 < g 2 by simpa using h2)))
  let S := Finset.Icc 2 (N+2)
  have hmem : 2 ∈ S := Finset.mem_Icc.mpr ⟨le_rfl,by omega⟩
  obtain ⟨m,hm,hbest⟩ := Finset.exists_max_image S g ⟨2,hmem⟩
  have hm' : 1 < m := (Finset.mem_Icc.mp hm).1
  have hobj (k : ℕ) (hk : 1 < k) : g k ≤ g m := by
    by_cases ht : k ≤ N+2
    · exact hbest k (Finset.mem_Icc.mpr ⟨hk,ht⟩)
    have hk0 : 0 < k := by omega
    have hkR : (0 : ℝ) < k := by exact_mod_cast hk0
    calc
      g k = ((sigma 1 k : ℝ) / k) / (k : ℝ) ^ e := by
        unfold g
        rw [Real.rpow_add hkR, Real.rpow_one, div_div]
      _ ≤ (1+log k) / (k : ℝ) ^ e :=
        div_le_div_of_nonneg_right
          ((abundancy_le_harmonic hk0).trans (harmonic_le_one_add_log k)) (by positivity)
      _ = (k : ℝ)^(-e) + log k / (k : ℝ)^e := by
        rw [add_div, one_div, Real.rpow_neg hkR.le]
      _ ≤ g 2 := le_of_lt (hN k (by omega))
      _ ≤ g m := hbest 2 hmem
  have hlog {j : ℕ} (hj : 1 < j) :
      log ((sigma 1 j : ℝ) / (j : ℝ) ^ (1+e)) = score e j := by
    have h : 0 < (j : ℝ) := by exact_mod_cast (by omega : 0 < j)
    rw [log_div (by positivity) (by positivity), log_rpow h]
    unfold score height
    ring
  refine ⟨m,hm',fun k hk => ?_⟩
  rw [← hlog hk, ← hlog hm']
  have hk0 : 0 < k := by omega
  exact log_le_log (by positivity) (hobj k hk)

/-- The three analytic estimates are explicit arguments. -/
theorem criteriaFromEstimates
    (upper : ∀ (_ : RiemannHypothesis) (n : ℕ), 5041 ≤ n →
      (sigma 1 n : ℝ) ≤ exp eulerMascheroniConstant * (n : ℝ) * log (log n))
    (hB : ∀ n : ℕ, 20 ≤ n → B n ≤ exp eulerMascheroniConstant * (n : ℝ) * log (log n) +
      7 * (n : ℝ) / log n)
    (osc : ¬ RiemannHypothesis →
      ∃ β C : ℝ, 0 < β ∧ β < 1 / 2 ∧ 0 < C ∧
        ∀ N : ℕ, ∃ n : ℕ, N ≤ n ∧ 3 ≤ n ∧
          exp eulerMascheroniConstant * (n : ℝ) * log (log n) +
            C * (n : ℝ) * log (log n) / Real.rpow (log n) β ≤ (sigma 1 n : ℝ)) :
    (RiemannHypothesis ↔ Monotonicity) ∧
    (RiemannHypothesis ↔ EventuallyNondecreasing) ∧
    (RiemannHypothesis ↔ BoundedBelow) := by
  have forward (h : RiemannHypothesis) : Monotonicity := by
    refine OMA.R_oeis_a279609_R1.main A279609Replay.h1 CA279609.supportBound ?_
      A279609.smoothBound
    intro n hn
    have hpos : (0:ℝ) < n := by exact_mod_cast (by omega : 0 < n)
    apply (div_le_iff₀ hpos).mpr
    rw [mul_right_comm]
    exact upper h n hn
  have lagarias : LagariasBound := by
    intro n hn
    have hl : 0 < log n := log_pos (by exact_mod_cast (by omega : 1 < n))
    apply (hB n hn).trans
    gcongr
    norm_num
  have back (hD : BoundedBelow) : RiemannHypothesis := by
    obtain ⟨K,hK,hU⟩ := uniform_upper maximizers lagarias hD
    by_contra hRH
    obtain ⟨β,C,hb,hhalf,hC,events⟩ := osc hRH
    have ht : Tendsto (fun n : ℕ => log n) atTop atTop :=
      Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
    have hr : Tendsto (fun n : ℕ => (log n)^(1-β)) atTop atTop :=
      (tendsto_rpow_atTop (show 0 < 1-β by linarith)).comp ht
    obtain ⟨N,hN⟩ := eventually_atTop.1
      (hU.and (((Real.tendsto_log_atTop.comp ht).eventually (eventually_ge_atTop (1 : ℝ))).and
        (hr.eventually (eventually_gt_atTop (K/C)))))
    obtain ⟨n,hn,hn3,hbad⟩ := events N
    obtain ⟨hu,hh,hx⟩ := hN n hn
    have hn0 : (0 : ℝ) < n := by exact_mod_cast (by omega : 0 < n)
    have hl : 0 < log n := log_pos (by exact_mod_cast (by omega : 1 < n))
    change 1 ≤ log (log n) at hh
    change K / C < (log n)^(1-β) at hx
    rw [Real.rpow_sub hl, Real.rpow_one] at hx
    have hsmall : K / log n < C / (log n)^β := by
      field_simp at hx ⊢
      linarith
    have hgap : K / log n < C * log (log n) / (log n)^β := by
      apply hsmall.trans_le
      exact div_le_div_of_nonneg_right (le_mul_of_one_le_right hC.le hh) (by positivity)
    have hlarge := (div_le_iff₀ hn0).mp hu
    have hf := mul_lt_mul_of_pos_right hgap hn0
    change _ + C * (n : ℝ) * log (log n) / (log n)^β ≤ _ at hbad
    apply (not_lt_of_ge (hbad.trans hlarge))
    calc
      _ = exp eulerMascheroniConstant * (n : ℝ) * log (log n) + K / log n * n := by ring
      _ < exp eulerMascheroniConstant * (n : ℝ) * log (log n) +
        C * log (log n) / (log n)^β * n := by linarith only [hf]
      _ = _ := by ring
  have ev := fun h => eventually_of_monotone (forward h)
  have bd := bounded_of_eventually maximizers
  exact ⟨⟨forward,fun h => back (bd (eventually_of_monotone h))⟩,
    ⟨ev,fun h => back (bd h)⟩,⟨fun h => bd (ev h),back⟩⟩

end A279609Port

#print axioms A279609Port.criteriaFromEstimates
