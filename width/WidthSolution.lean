/- The Clock Within · Scalar proof of the 0.289 bound, Part A. CC0 1.0. -/
import WidthChallenge
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

noncomputable section
namespace ClockWithin.Width

variable {u x : ℝ} {N j : ℕ}

/-! ## The factors after the first two -/

/-- The right endpoint of the search interval is positive. -/
private lemma U_pos : 0 < U := by norm_num [U]

/-- Every scaled parameter is nonnegative when u is nonnegative. -/
private lemma z_nonneg (hu : 0 ≤ u) (j : ℕ) : 0 ≤ z u j := by
  unfold z
  positivity

/-- Moving one level faster divides the scaled parameter by four. -/
private lemma z_prev (u : ℝ) (hN : 1 ≤ N) : z u (N - 1) = 4 * z u N := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : N ≠ 0)
  simp only [z, Nat.succ_sub_one, pow_succ]
  ring

/-- All the denominators are positive throughout the closed search range. -/
private lemma denom_pos (hu : u ∈ Set.Icc 0 U) (j : ℕ) : 0 < 1 - z u j / 2 := by
  have h : z u j ≤ U :=
    (div_le_self hu.1 (one_le_pow₀ (by norm_num : (1 : ℝ) ≤ 4))).trans hu.2
  unfold U at h
  linarith

/-- From level 2 onward the scaled parameter is at most 3/32. -/
private lemma z_small (hu : u ∈ Set.Icc 0 U) (hj : 2 ≤ j) : z u j ≤ 3 / 32 := by
  calc
    z u j ≤ u / 4 ^ 2 := div_le_div_of_nonneg_left hu.1 (by norm_num)
      (pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 4) hj)
    _ ≤ U / 4 ^ 2 := div_le_div_of_nonneg_right hu.2 (by norm_num)
    _ ≤ 3 / 32 := by norm_num [U]

/-- On this short interval the transfer factor lies between a positive line and one. -/
private lemma d_bounds (hx : 0 ≤ x) (hs : x ≤ 3 / 32) :
    0 < 1 - (31 / 10) * x ∧ 1 - (31 / 10) * x ≤ d x ∧ d x ≤ 1 := by
  have h : 0 < 1 - x / 2 := by linarith
  unfold d f
  refine ⟨by linarith, (le_div_iff₀ h).mpr ?_, (div_le_iff₀ h).mpr ?_⟩ <;>
    nlinarith [mul_le_mul_of_nonneg_left hs hx]

/-- Each factor from level 2 onward is positive. -/
private lemma d_pos (hu : u ∈ Set.Icc 0 U) (hj : 2 ≤ j) : 0 < d (z u j) := by
  obtain ⟨hp, hl, _⟩ := d_bounds (z_nonneg hu.1 j) (z_small hu hj)
  exact hp.trans_le hl

/-- The product defining the lower weight is positive even when it is empty. -/
private lemma a_pos (hu : u ∈ Set.Icc 0 U) (N : ℕ) : 0 < a N u :=
  Finset.prod_pos fun _ hj => d_pos hu (Finset.mem_Ico.mp hj).1

/-- The product defining the lower weight is at most one. -/
private lemma a_le_one (hu : u ∈ Set.Icc 0 U) (N : ℕ) : a N u ≤ 1 := by
  apply Finset.prod_le_one
  · exact fun _ hj => (d_pos hu (Finset.mem_Ico.mp hj).1).le
  · exact fun j hj => (d_bounds (z_nonneg hu.1 j) (z_small hu (Finset.mem_Ico.mp hj).1)).2.2

/-- With two levels the product for the lower weight has no factors. -/
theorem a_two (u : ℝ) : a 2 u = 1 := by simp [a]

/-- Adding level N appends its transfer factor to the lower weight. -/
private lemma a_succ (hN : 2 ≤ N) (u : ℝ) : a (N + 1) u = a N u * d (z u N) :=
  Finset.prod_Ico_succ_top hN (fun j => d (z u j))

/-- The full circuit is the first two transfer factors times the lower weight. -/
theorem G_split (hN : 2 ≤ N) (u : ℝ) : G N u = d u * d (u / 4) * a N u := by
  rw [G, ← Finset.prod_range_mul_prod_Ico (fun j => d (z u j)) hN]
  simp [Finset.prod_range_succ, a, z]

/-! ## A uniform lower bound for the ratio a / b -/

/-- This product is the reciprocal of the ratio appearing inside the width logarithm. -/
private def P (N : ℕ) (u : ℝ) : ℝ := a N u * (1 - z u (N - 1) / 2)

/-- The last linear factor reserves enough for every remaining level. -/
private def r (x : ℝ) : ℝ := 1 - (31 / 30) * x

/-- Three exact factors followed by a linear bound suffice for all loop sizes. -/
private def K (u : ℝ) : ℝ := d (z u 2) * d (z u 3) * d (z u 4) * r (z u 4)

/-- The linear factor is positive in the range where it is used. -/
private lemma r_pos (hu : u ∈ Set.Icc 0 U) (hj : 2 ≤ j) : 0 < r (z u j) := by
  unfold r
  linarith [z_small hu hj]

/-- All four factors of the uniform lower bound are positive. -/
private lemma K_pos (hu : u ∈ Set.Icc 0 U) : 0 < K u :=
  mul_pos (mul_pos (mul_pos (d_pos hu le_rfl) (d_pos hu (by decide)))
    (d_pos hu (by decide))) (r_pos hu (by decide))

/-- Adding a level cannot increase the ratio a / b. -/
private lemma P_succ_le (hu : u ∈ Set.Icc 0 U) (hN : 2 ≤ N) :
    P (N + 1) u ≤ P N u := by
  rw [P, P, a_succ hN, Nat.add_sub_cancel, mul_assoc, z_prev u (by omega : 1 ≤ N)]
  apply mul_le_mul_of_nonneg_left _ (a_pos hu N).le
  rw [d, div_mul_cancel₀ _ (denom_pos hu N).ne', f]
  nlinarith [mul_le_mul_of_nonneg_left (z_small hu hN) (z_nonneg hu.1 N)]

/-- One new transfer factor and the new linear factor cover the previous linear factor. -/
private lemma tail_step (hu : u ∈ Set.Icc 0 U) (hN : 2 ≤ N) :
    r (z u (N - 1)) ≤ d (z u N) * r (z u N) := by
  rw [z_prev u (by omega : 1 ≤ N)]
  refine le_trans ?_ (mul_le_mul_of_nonneg_right
    (d_bounds (z_nonneg hu.1 N) (z_small hu hN)).2.1 (r_pos hu hN).le)
  unfold r
  nlinarith [sq_nonneg (z u N)]

/-- Starting at five levels, extending the product preserves the lower bound K. -/
private lemma K_le_tail (hu : u ∈ Set.Icc 0 U) (hN : 5 ≤ N) :
    K u ≤ a N u * r (z u (N - 1)) := by
  induction N, hN using Nat.le_induction with
  | base =>
    rw [a_succ (by decide : 2 ≤ 4), a_succ (by decide : 2 ≤ 3), a_succ le_rfl, a_two, one_mul]
    exact le_rfl
  | succ n hn ih =>
    have hn' : 2 ≤ n := by omega
    rw [a_succ hn', Nat.add_sub_cancel, mul_assoc]
    exact ih.trans (mul_le_mul_of_nonneg_left (tail_step hu hn') (a_pos hu n).le)

/-- The same lower bound works for every N ≥ 2, including the three short products. -/
private lemma K_le_P (hu : u ∈ Set.Icc 0 U) (hN : 2 ≤ N) : K u ≤ P N u := by
  have large (m : ℕ) (hm : 5 ≤ m) : K u ≤ P m u := by
    refine (K_le_tail hu hm).trans (mul_le_mul_of_nonneg_left ?_ (a_pos hu m).le)
    unfold r
    linarith [z_nonneg hu.1 (m - 1)]
  by_cases h : 5 ≤ N
  · exact large N h
  have h4 := (large 5 le_rfl).trans (P_succ_le hu (by decide : 2 ≤ 4))
  have h3 := h4.trans (P_succ_le hu (by decide : 2 ≤ 3))
  have h2 := h3.trans (P_succ_le hu le_rfl)
  rcases show N = 2 ∨ N = 3 ∨ N = 4 by omega with rfl | rfl | rfl
  · exact h2
  · exact h3
  · exact h4

/-! ## The crossing lies strictly between the two rational endpoints -/

/-- For the left endpoint the first two factors already give a product below one. -/
private lemma G_low (hN : 2 ≤ N) : G N L < 1 := by
  rw [G_split hN]
  have h : 0 ≤ d L * d (L / 4) := by norm_num [L, d, f]
  refine lt_of_le_of_lt (mul_le_of_le_one_right h
    (a_le_one (by norm_num [L, U, Set.mem_Icc]) N)) ?_
  norm_num [L, d, f]

/-- At the right endpoint even the lower bound on the full product exceeds one. -/
private lemma G_high (hN : 2 ≤ N) : 1 < G N U := by
  have hu : U ∈ Set.Icc 0 U := ⟨U_pos.le, le_rfl⟩
  have h : 0 ≤ d U * d (U / 4) := by norm_num [U, d, f]
  have hKa : K U ≤ a N U := (K_le_P hu hN).trans
    (mul_le_of_le_one_right (a_pos hu N).le (by linarith [z_nonneg hu.1 (N - 1)]))
  rw [G_split hN]
  refine lt_of_lt_of_le ?_ (mul_le_mul_of_nonneg_left hKa h)
  norm_num [K, d, z, U, f, r]

/-- The full product is continuous on the search interval because no denominator vanishes. -/
private lemma G_continuous (N : ℕ) : ContinuousOn (G N) (Set.Icc L U) := by
  unfold G
  apply continuousOn_finset_prod (f := fun j u => d (z u j))
  intro j _
  have hz : Continuous (fun u => z u j) := continuous_id.div_const _
  have hf : Continuous (fun u => f (z u j)) :=
    (continuous_const.sub (continuous_const.mul hz)).add (hz.pow 2)
  have hg : Continuous (fun u => 1 - z u j / 2) := continuous_const.sub (hz.div_const 2)
  exact hf.continuousOn.div hg.continuousOn fun u hu =>
    (denom_pos ⟨(by norm_num [L] : (0 : ℝ) ≤ L).trans hu.1, hu.2⟩ j).ne'

/-- The intermediate value theorem gives a root strictly inside the interval for every N ≥ 2. -/
theorem root_exists : RootExists := by
  intro N hN
  obtain ⟨u, hu, he⟩ := intermediate_value_Ioo (by norm_num [L, U] : L ≤ U)
    (G_continuous N) (show (1 : ℝ) ∈ Set.Ioo (G N L) (G N U) from ⟨G_low hN, G_high hN⟩)
  exact ⟨u, hu.1, hu.2, he⟩

/-! ## Compare each of the four factors with its chord from zero -/

/-- Each transfer factor used in K lies above the straight line joining its endpoint values. -/
private lemma d_chord {t : ℝ} (ht : 0 < t) (ht1 : t ≤ 1) (hx : 0 ≤ x) (hs : x ≤ 3 / 32) :
    1 - t + t * d x ≤ d (t * x) := by
  have h : 0 < 1 - x / 2 := by linarith
  have h' : 0 < 1 - t * x / 2 := by linarith [mul_le_of_le_one_left hx ht1]
  rw [d, d, ← mul_div_assoc, add_div' _ _ _ h.ne', div_le_div_iff₀ h h']
  unfold f
  -- After clearing denominators, the difference is t (1−t) x² / 2.
  linarith only [mul_nonneg (mul_nonneg ht.le (sub_nonneg.mpr ht1)) (sq_nonneg x)]

/-- The logarithm of a quantity above a positive chord is at least the chord of the logarithms. -/
private lemma log_chord {t y : ℝ} (ht : 0 < t) (ht1 : t ≤ 1)
    (hx : 0 < x) (h : 1 - t + t * x ≤ y) : t * Real.log x ≤ Real.log y := by
  have hp : 0 < 1 - t + t * x :=
    add_pos_of_nonneg_of_pos (sub_nonneg.mpr ht1) (mul_pos ht hx)
  refine le_trans ?_ (Real.log_le_log hp h)
  have hc := strictConcaveOn_log_Ioi.concaveOn.2
    (Set.mem_Ioi.mpr (by norm_num : (0 : ℝ) < 1)) (Set.mem_Ioi.mpr hx)
    (sub_nonneg.mpr ht1) ht.le (sub_add_cancel 1 t)
  simpa only [smul_eq_mul, Real.log_one, mul_zero, zero_add, mul_one] using hc

/-- The logarithm of K is the sum of the logarithms of its four positive factors. -/
private lemma log_K (hu : u ∈ Set.Icc 0 U) :
    Real.log (K u) = Real.log (d (z u 2)) + Real.log (d (z u 3)) +
      Real.log (d (z u 4)) + Real.log (r (z u 4)) := by
  have h2 := d_pos hu (by decide : 2 ≤ 2)
  have h3 := d_pos hu (by decide : 2 ≤ 3)
  have h4 := d_pos hu (by decide : 2 ≤ 4)
  have hr := r_pos hu (by decide : 2 ≤ 4)
  rw [K, Real.log_mul (mul_pos (mul_pos h2 h3) h4).ne' hr.ne',
    Real.log_mul (mul_pos h2 h3).ne' h4.ne', Real.log_mul h2.ne' h3.ne']

/-- Adding the four chord estimates compares log K at u with its value at the upper endpoint. -/
private lemma log_K_chord (hu : 0 < u) (huU : u ≤ U) :
    u / U * Real.log (K U) ≤ Real.log (K u) := by
  have hU : U ∈ Set.Icc 0 U := ⟨U_pos.le, le_rfl⟩
  have ht := div_pos hu U_pos
  have ht1 := (div_le_one U_pos).mpr huU
  have hz (i : ℕ) : z u i = u / U * z U i := by
    rw [z, z, ← mul_div_assoc, div_mul_cancel₀ _ U_pos.ne']
  have hd (i : ℕ) (hi : 2 ≤ i) :
      u / U * Real.log (d (z U i)) ≤ Real.log (d (z u i)) := by
    apply log_chord ht ht1 (d_pos hU hi)
    rw [hz i]
    exact d_chord ht ht1 (z_nonneg U_pos.le i) (z_small hU hi)
  have hr : u / U * Real.log (r (z U 4)) ≤ Real.log (r (z u 4)) := by
    apply log_chord ht ht1 (r_pos hU (by decide))
    rw [hz 4, r, r]
    exact le_of_eq (by ring)
  rw [log_K hU, log_K ⟨hu.le, huU⟩, mul_add, mul_add, mul_add]
  exact add_le_add (add_le_add (add_le_add (hd 2 le_rfl) (hd 3 (by decide)))
    (hd 4 (by decide))) hr

/-! ## The exact rational certificate at the right endpoint -/

/-- Multiplying the first six terms of the exponential series by K at U gives more than one. -/
private lemma taylor_check :
    1 < K U * ∑ i ∈ Finset.range 6, (c * U) ^ i / (i.factorial : ℝ) := by
  norm_num [Finset.sum_range_succ, Nat.factorial, K, r, z, d, f, c, U]

/-- The remaining nonnegative terms of the exponential series preserve the strict inequality. -/
private lemma log_K_endpoint : -(c * U) < Real.log (K U) := by
  have hp := K_pos (show U ∈ Set.Icc 0 U from ⟨U_pos.le, le_rfl⟩)
  have he := Real.sum_le_exp_of_nonneg (by norm_num [c, U] : 0 ≤ c * U) 6
  have h := Real.log_pos (taylor_check.trans_le (mul_le_mul_of_nonneg_left he hp.le))
  rw [Real.log_mul hp.ne' (Real.exp_pos _).ne', Real.log_exp] at h
  linarith

/-- At every positive u up to U, the logarithm of the reciprocal width ratio exceeds −cu. -/
private lemma log_P_bound (hN : 2 ≤ N) (hu : 0 < u) (huU : u ≤ U) :
    -(c * u) < Real.log (P N u) := by
  have h : u ∈ Set.Icc 0 U := ⟨hu.le, huU⟩
  calc
    -(c * u) = u / U * -(c * U) := by
      rw [mul_neg, mul_left_comm, div_mul_cancel₀ _ U_pos.ne', mul_comm]
    _ < u / U * Real.log (K U) :=
      mul_lt_mul_of_pos_left log_K_endpoint (div_pos hu U_pos)
    _ ≤ Real.log (K u) := log_K_chord hu huU
    _ ≤ Real.log (P N u) := Real.log_le_log (K_pos h) (K_le_P h hN)

/-- The scalar width bound holds everywhere in the positive range through 1.49, even away from a root. -/
theorem uniform_width : UniformWidth := by
  intro N hN u hu huU
  have h : u ∈ Set.Icc 0 U := ⟨hu.le, huU⟩
  refine ⟨a_pos h N, inv_pos.mpr (denom_pos h _), (div_lt_iff₀ hu).mpr ?_⟩
  have hratio : b N u / a N u = (P N u)⁻¹ := by
    rw [← inv_div, b, div_inv_eq_mul, P]
  rw [hratio, Real.log_inv]
  linarith only [log_P_bound hN hu huU]

/-- The very same root that closes the product gives positive weights and a width below 0.289. -/
theorem root_with_width : RootWithWidth := by
  intro N hN
  obtain ⟨u, hlo, hhi, he⟩ := root_exists N hN
  have hu : 0 < u := (by norm_num [L] : 0 < L).trans hlo
  exact ⟨u, hlo, hhi, he, uniform_width N hN u hu hhi.le⟩

#print axioms root_exists
#print axioms uniform_width
#print axioms root_with_width

end ClockWithin.Width
