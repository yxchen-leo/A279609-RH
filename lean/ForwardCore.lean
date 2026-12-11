import A279609

/-!
# Connecting the extended prefix to the large-height theorem
We use the previously proved H1, H2 and H4. The analytic upper bound
is only needed at height 74500 and above. The short private lemmas
for convexity, chaining and the finite prefix are from A279609.lean.
-/
namespace A279609Forward
open Real Set OMA.S_oeis_a279609 CA279609 A279609Certificate A279609StepProof
open A279609Trace A279609FirstSteps
open ArithmeticFunction (sigma)

private theorem interpolate {a b e C K s : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hC : 0 ≤ C) (hK : 0 ≤ K) (hs : s ∈ Icc a b)
    (hl : C * exp (e*a) ≤ K * log a) (hr : C * exp (e*b) ≤ K * log b) :
    C * exp (e*s) ≤ K * log s := by
  have hExp : ConvexOn ℝ (Ioi 0) (fun x : ℝ => exp (e*x)) := by
    refine ⟨convex_Ioi _, ?_⟩
    intro x hx y hy u v hu hv huv
    have h := convexOn_exp.2 (mem_univ (e*x)) (mem_univ (e*y)) hu hv huv
    simpa only [smul_eq_mul, mul_add, mul_left_comm e] using h
  have hfun : ConvexOn ℝ (Ioi 0) (fun x : ℝ => C * exp (e*x) - K * log x) :=
    (hExp.smul hC).sub (strictConcaveOn_log_Ioi.concaveOn.smul hK)
  have hmax := hfun.le_max_of_mem_Icc ha hb hs
  exact sub_nonpos.mp (hmax.trans (max_le (sub_nonpos.mpr hl) (sub_nonpos.mpr hr)))

private theorem slope_step {a b e C K : ℝ} {g : ℝ → ℝ}
    (ha : 100 ≤ a) (hab : a ≤ b) (he : 0 < e) (hC : 0 < C) (hK : 0 < K)
    (hl : C * exp (e*a) ≤ K * log a) (hr : C * exp (e*b) ≤ K * log b)
    (hcap : ∀ s ∈ Icc a b, e * s * log s ≤ 3/2)
    (hg : Continuous g)
    (hg' : ∀ s : ℝ, 100 ≤ s → ∃ d : ℝ, HasDerivAt g d s ∧
      exp s * (K * (log s + (3/2)/s)) ≤ d) :
    g a - exp a * (C * exp (e*a)) ≤ g b - exp b * (C * exp (e*b)) := by
  let f (s : ℝ) := g s - exp s * (C * exp (e*s))
  have hcontinuous : Continuous f := by dsimp [f]; fun_prop
  have hderiv (s : ℝ) (hs : s ∈ Ioo a b) : ∃ w, HasDerivAt f w s ∧ 0 ≤ w := by
    have hs100 : 100 ≤ s := ha.trans hs.1.le
    have hspos : 0 < s := by linarith
    have hsI : s ∈ Icc a b := ⟨hs.1.le, hs.2.le⟩
    obtain ⟨d, hd, hdge⟩ := hg' s hs100
    have hi := interpolate (by linarith : 0<a) (by linarith : 0<b) hC.le hK.le hsI hl hr
    have hc : e * log s ≤ (3/2)/s := by
      apply (le_div_iff₀ hspos).mpr
      simpa [mul_right_comm] using hcap s hsI
    have bound : (1+e) * (C * exp (e*s)) ≤ K * (log s + (3/2)/s) := calc
      _ ≤ (1+e) * (K * log s) := mul_le_mul_of_nonneg_left hi (by linarith)
      _ = K * (log s + e * log s) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (add_le_add (le_refl (log s)) hc) hK.le
    have hlin : HasDerivAt (fun x : ℝ => e*x) e s := by
      apply hasDerivAt_const_mul
    have hpow : HasDerivAt (fun x : ℝ => exp x * (C * exp (e*x)))
        (exp s * ((1+e) * (C * exp (e*s)))) s := by
      rw [show exp s * ((1+e) * (C * exp (e*s))) =
        exp s * (C * exp (e*s)) + exp s * (C * (exp (e*s) * e)) by ring]
      exact (Real.hasDerivAt_exp s).mul (hlin.exp.const_mul C)
    exact ⟨_, hd.sub hpow,
      sub_nonneg.mpr ((mul_le_mul_of_nonneg_left bound (exp_pos s).le).trans hdge)⟩
  have hmono : MonotoneOn f (Icc a b) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc a b) hcontinuous.continuousOn
    · rw [interior_Icc]
      intro x hx
      obtain ⟨w, hd, _⟩ := hderiv x hx
      exact hd.differentiableAt.differentiableWithinAt
    · rw [interior_Icc]
      intro x hx
      obtain ⟨w, hd, hw⟩ := hderiv x hx
      rwa [hd.deriv]
  exact hmono (left_mem_Icc.mpr hab) (right_mem_Icc.mpr hab) hab

private theorem chain {P : ℕ → Prop} {f : ℕ → ℤ}
    (h : ∀ m n : ℕ, P m → P n → m < n → (∀ k, m < k → k < n → ¬ P k) → f m ≤ f n)
    (m n : ℕ) (hm : P m) (hn : P n) (hmn : m < n) : f m ≤ f n := by
  suffices H : ∀ d a b : ℕ, b-a=d → P a → P b → a<b → f a ≤ f b from H _ m n rfl hm hn hmn
  intro d
  induction d using Nat.strong_induction_on with
  | h d ih =>
    intro a b hd ha hb hab
    by_cases gap : ∃ k, a < k ∧ k < b ∧ P k
    · obtain ⟨k, hak, hkb, hk⟩ := gap
      exact le_trans (ih (k-a) (by omega) a k rfl ha hk hak)
        (ih (b-k) (by omega) k b rfl hk hb hkb)
    · exact h a b ha hb hab (fun k hak hkb hk => gap ⟨k,hak,hkb,hk⟩)
private theorem best_one : Best 1 2 := by
  refine ⟨Nat.prime_two, fun q hq hne => ?_⟩
  have hq2 : (2:ℝ) < q := by exact_mod_cast (by have := hq.two_le; omega : 2 < q)
  have hq0 := hq.pos
  have hqR : 0 < (q:ℝ) := by positivity
  simp only [Nat.factorization_one,Finsupp.coe_zero,Pi.zero_apply,rate_formula hq,
    rate_formula Nat.prime_two,pow_zero,ArithmeticFunction.sigma_one,Nat.cast_one,mul_one,Nat.cast_ofNat]
  have hlog := log_lt_log (by norm_num : (0:ℝ)<2) hq2
  have htop : log (1+1/(q:ℝ)) < log (1+1/2) := by
    apply log_lt_log (by positivity)
    linarith [one_div_lt_one_div_of_lt (by norm_num : (0:ℝ)<2) hq2]
  have hl : 0 < log (2:ℝ) := log_pos (by norm_num)
  exact (div_lt_div_of_pos_right htop (hl.trans hlog)).trans_le
    (div_le_div_of_nonneg_left (log_nonneg (by norm_num)) hl hlog.le)

private theorem two_dvd_ca {n : ℕ} (h : IsCA n) : 2 ∣ n := by
  by_cases hn : 2 < n
  · simpa using force_next hn h (by decide : 0 < 1) (one_dvd n) h.1 best_one
  · have : n = 2 := by have := h.1; omega
    simp [this]

private theorem proper_multiple {u n : ℕ} (hd : u ∣ n) (hn : 0 < n)
    (hlt : n < 2*u) : n = u := by
  obtain ⟨a,rfl⟩ := hd
  have h : a < 2 := by
    by_contra! h
    nlinarith [Nat.mul_le_mul_left u h]
  interval_cases a <;> simp_all

private theorem prefix_mono {u v : ℕ} (h : Prefix u v) :
    ∀ {m n : ℕ}, 2 ≤ u → u ∣ m → u ∣ n → 0 < m → m ≤ n → n < 2*v →
      (m = u ∨ IsCA m) → (n = u ∨ IsCA n) → F m ≤ F n := by
  induction h with
  | last u =>
    intro m n hu hdm hdn hm hmn hn _ _
    rw [proper_multiple hdm hm (by omega), proper_multiple hdn (by omega) hn]
  | @step u p v hb hf _ ih =>
    intro m n hu hdm hdn hm hmn hn hcm hcn
    have hum := Nat.le_of_dvd hm hdm
    have hp1 := hb.1.one_lt
    have hup : 2 ≤ u*p := by nlinarith [Nat.le_mul_of_pos_right u hb.1.pos]
    by_cases hnu : n = u
    · have : m = n := by omega
      simp [this]
    have hdn' := force_next (by omega : 2 < n) (hcn.resolve_left hnu) (by omega) hdn (by omega) hb
    by_cases hmu : m = u
    · rw [hmu]
      apply hf.trans (ih hup (dvd_refl _) hdn' (by omega) (Nat.le_of_dvd (by omega) hdn') hn
        (Or.inl rfl) (Or.inr (hcn.resolve_left hnu)))
    · have hdm' := force_next (by omega : 2 < m) (hcm.resolve_left hmu) (by omega) hdm (by omega) hb
      exact ih hup hdm' hdn' hm hmn hn (Or.inr (hcm.resolve_left hmu)) (Or.inr (hcn.resolve_left hnu))


theorem twelve_dvd {n : ℕ} (h : IsCA n) (hn : 5040 < n) : 12 ∣ n := by
  have hd : 6 ∣ n := force_next (by omega) h (by decide : 0 < 2) (two_dvd_ca h) (by omega) best_two
  exact force_next (by omega) h (by decide : 0 < 6) hd (by omega) best_six

/-- A maximizer strictly larger than the endpoint has a supporting
parameter strictly below every rate recorded in the prefix. -/
theorem below_ceiling {n : ℕ} {e : ℝ} (hn : 2 < n) (he : 0 < e) (hs : Supports e n)
    (ps : List ℕ) {u : ℕ} {c : ℝ} (hu : 0 < u) (h : Ordered u c ps)
    (steps : Steps u ps) (hlt : u * ps.prod < n) : e < c := by
  induction ps generalizing u c with
  | nil =>
    simp only [List.prod_nil, Nat.mul_one] at hlt
    have hex : ∃ q, u.factorization q < n.factorization q := by
      by_contra! hle
      exact hlt.not_ge (Nat.le_of_dvd hu
        ((Nat.factorization_le_iff_dvd (by omega : n ≠ 0) hu.ne').mp hle))
    obtain ⟨q,hq⟩ := hex
    have hqp : q.Prime := Nat.prime_of_mem_primeFactors
      (show q ∈ n.factorization.support from Finsupp.mem_support_iff.mpr (by omega))
    exact (occupied_rate_ge hn he hs hqp hq).trans_lt (h q hqp)
  | cons p ps ih =>
    rw [List.prod_cons, ← Nat.mul_assoc] at hlt
    exact (ih (Nat.mul_pos hu steps.1.1.pos) h.2 steps.2.2 hlt).trans h.1

/-- If two maximizers share a parameter and the second lies above the
certificate, then the first one contains every factor of its endpoint. -/
theorem endpoint_dvd {m n : ℕ} {e : ℝ} (hm : 2 < m) (hn : 2 < n)
    (hca : IsCA m) (he : 0 < e) (hsm : Supports e m) (hsn : Supports e n)
    (ps : List ℕ) {u : ℕ} {c : ℝ} (hu : 0 < u) (h : Ordered u c ps)
    (steps : Steps u ps) (hlt : u * ps.prod < n) (hd : u ∣ m) :
    u * ps.prod ∣ m := by
  induction ps generalizing u c with
  | nil => simpa using hd
  | cons p ps ih =>
    rw [List.prod_cons, ← Nat.mul_assoc] at hlt ⊢
    have hup := Nat.mul_pos hu steps.1.1.pos
    have hrate := below_ceiling hn he hsn ps hup h.2 steps.2.2 hlt
    have hum : u < m := by
      refine (Nat.le_of_dvd (by omega : 0 < m) hd).lt_of_ne ?_
      intro heq
      subst u
      exact hrate.not_ge (next_rate_le hca.1 hsm steps.1.1)
    exact ih hup h.2 steps.2.2 hlt (force_next hm hca hu hd hum steps.1)

theorem monotonicity (ps : List ℕ) (ho : Ordered 12 (nextRate 6 2) ps)
    (hst : Steps 12 ps) (hv : 74500 ≤ log ((12 * ps.prod : ℕ) : ℝ))
    (hvpos : 0 < 12 * ps.prod)
    (robin : ∀ j : ℕ, 74500 ≤ log j →
      (sigma 1 j : ℝ) / j ≤ exp eulerMascheroniConstant * log (log j)) :
    Monotonicity := by
  obtain ⟨g, hg, values, slope⟩ := A279609.smoothBound
  intro m n hm hn hmn
  apply chain (P := IsCA) (f := F) ?_ m n hm hn hmn
  intro a b ha hb hab hadj
  by_cases hcut : log (b : ℝ) ≤ 65588
  · exact A279609Replay.h1 a b ha hb hab hcut
  obtain ⟨hm0, hstart, e, C, he, hC, hleft, hright, hcap⟩ :=
    CA279609.supportBound a b ha hb hab hadj (lt_of_not_ge hcut)
  have ha0 : 0 < (a : ℝ) := by exact_mod_cast (by omega : 0 < a)
  have hb0 : 0 < (b : ℝ) := by exact_mod_cast (by omega : 0 < b)
  have hab' : log (a : ℝ) ≤ log (b : ℝ) := Real.log_le_log ha0 (by exact_mod_cast hab.le)
  have ha12 := twelve_dvd ha hm0
  by_cases hbv : b ≤ 12 * ps.prod
  · exact prefix_mono (prefix_of_steps 12 ps hst) (by decide) ha12 (twelve_dvd hb (by omega))
      (by omega) hab.le (by omega) (Or.inr ha) (Or.inr hb)
  obtain ⟨t,ht,hsa,hsb,_⟩ := common_support ha hb hab hadj
  have hd := endpoint_dvd (by omega) (by omega) ha ht hsa hsb ps (by decide) ho hst
    (lt_of_not_ge hbv) ha12
  have hlarge : 74500 ≤ log a := hv.trans (Real.log_le_log (by exact_mod_cast hvpos)
    (by exact_mod_cast Nat.le_of_dvd (by omega : 0 < a) hd))
  have h := slope_step hstart hab' he hC (exp_pos eulerMascheroniConstant)
    (hleft.trans_le (robin a hlarge)) (hright.trans_le (robin b (hlarge.trans hab'))) hcap hg slope
  rw [values a (by omega), values b (by omega), exp_log ha0, exp_log hb0, hleft, hright,
    mul_div_cancel₀ _ ha0.ne', mul_div_cancel₀ _ hb0.ne'] at h
  simpa only [F, Int.floor_sub_natCast] using Int.floor_mono h

end A279609Forward
#print axioms A279609Forward.monotonicity
