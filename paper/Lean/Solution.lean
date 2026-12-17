/- The Clock Within. CC0 1.0. No extra assumptions beyond Challenge.lean. -/
import Challenge
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Matrix
namespace ClockWithin

theorem lost_pasts (ι : Type*) [Fintype ι] : LostPasts ι := by
  intro x y ε hsum hdist
  refine ⟨(1 / 2 : ℝ) • (x + y), rfl, ?_⟩
  intro κ inst P hP hcol i
  have hbound (j : ι) : |2 * P i j - 1| ≤ 1 := by
    have hu : P i j ≤ 1 :=
      (Finset.single_le_sum (f := fun k => P k j)
        (fun k _ => hP k j) (Finset.mem_univ i)).trans_eq (hcol j)
    exact abs_le.mpr ⟨by linarith [hP i j], by linarith⟩
  -- Centering each row coefficient uses the equality of totals.
  have hrow : |2 * ((P *ᵥ x) i - (P *ᵥ y) i)| ≤ ∑ j, |x j - y j| := by
    calc
      _ = |∑ j, (2 * P i j - 1) * (x j - y j)| := by
        congr 1
        unfold mulVec dotProduct
        rw [← Finset.sum_sub_distrib, Finset.mul_sum]
        have hz : ∑ j, (x j - y j) = 0 := by rw [Finset.sum_sub_distrib, hsum, sub_self]
        conv_lhs => rw [← sub_zero (∑ j, 2 * (P i j * x j - P i j * y j)), ← hz,
          ← Finset.sum_sub_distrib]
        apply Finset.sum_congr rfl
        intro j _
        ring
      _ ≤ ∑ j, |(2 * P i j - 1) * (x j - y j)| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ _ := Finset.sum_le_sum fun j _ => by
        rw [abs_mul]
        exact mul_le_of_le_one_left (abs_nonneg _) (hbound j)
  rw [mulVec_smul, mulVec_add, Pi.smul_apply, Pi.add_apply, smul_eq_mul]
  obtain ⟨hl, hu⟩ := abs_le.mp hrow
  constructor <;> apply abs_le.mpr <;> constructor <;> linarith

#print axioms lost_pasts

/-- Apply the continuous linear functional T ↦ w · T x term by term.
    The power series for the matrix then reduces to a real exponential. -/
theorem decay {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A : Matrix ι ι ℝ) (w x : ι → ℝ) (lam t : ℝ)
    (hw : w ᵥ* A = (-lam) • w) :
    w ⬝ᵥ ((NormedSpace.exp ℝ (t • A)) *ᵥ x) =
      Real.exp (-(t * lam)) * (w ⬝ᵥ x) := by
  letI : SeminormedRing (Matrix ι ι ℝ) := Matrix.linftyOpSemiNormedRing
  letI : NormedRing (Matrix ι ι ℝ) := Matrix.linftyOpNormedRing
  letI : NormedAlgebra ℝ (Matrix ι ι ℝ) := Matrix.linftyOpNormedAlgebra
  let L : Matrix ι ι ℝ →ₗ[ℝ] ℝ :=
    { toFun := fun T => w ⬝ᵥ (T *ᵥ x)
      map_add' := by intros; rw [add_mulVec, dotProduct_add]
      map_smul' := by intros; rw [smul_mulVec_assoc, dotProduct_smul]; rfl }
  have hp (n : ℕ) : w ⬝ᵥ (((t • A) ^ n) *ᵥ x) =
      (-(t * lam)) ^ n * (w ⬝ᵥ x) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ', ← mulVec_mulVec, smul_mulVec_assoc, dotProduct_smul,
        dotProduct_mulVec, hw, smul_dotProduct, ih, smul_eq_mul, smul_eq_mul, pow_succ]
      ring
  have hm := (NormedSpace.exp_series_hasSum_exp' (𝕂 := ℝ) (t • A)).map L
    L.continuous_of_finiteDimensional
  have hs := (NormedSpace.exp_series_hasSum_exp' (𝕂 := ℝ) (-(t * lam))).mul_right (w ⬝ᵥ x)
  rw [Real.exp_eq_exp_ℝ]
  refine HasSum.unique hm (hs.congr_fun ?_)
  intro n
  simp only [Function.comp_apply, map_smul, smul_eq_mul]
  change _ * (w ⬝ᵥ (((t • A) ^ n) *ᵥ x)) = _
  rw [hp, mul_assoc]

theorem dating (ι : Type*) [Fintype ι] [DecidableEq ι] : Dating ι := by
  intro A w x lam a b t hw hlam ha ht hx htotal hs
  have lo : a ≤ w ⬝ᵥ x := by
    calc
      a = ∑ i, a * x i := by rw [← Finset.mul_sum, htotal, mul_one]
      _ ≤ _ := by
        apply Finset.sum_le_sum
        intro i _
        by_cases hi : x i = 0
        · simp [hi]
        exact mul_le_mul_of_nonneg_right (hs i hi).1 (hx i)
  have hi : w ⬝ᵥ x ≤ b := by
    calc
      _ ≤ ∑ i, b * x i := by
        apply Finset.sum_le_sum
        intro i _
        by_cases hz : x i = 0
        · simp [hz]
        exact mul_le_mul_of_nonneg_right (hs i hz).2 (hx i)
      _ = b := by rw [← Finset.mul_sum, htotal, mul_one]
  have hwpos := ha.trans_le lo
  have hb := hwpos.trans_le hi
  dsimp only
  rw [decay A w x lam t hw]
  have hp := Real.exp_pos (-(t * lam))
  have hB := mul_pos hp hwpos
  refine ⟨hB, max_le ht ((div_le_iff₀ hlam).mpr ?_), (le_div_iff₀ hlam).mpr ?_⟩
  · rw [Real.log_div ha.ne' hB.ne', Real.log_mul hp.ne' hwpos.ne', Real.log_exp]
    linarith [Real.log_le_log ha lo]
  · rw [Real.log_div hb.ne' hB.ne', Real.log_mul hp.ne' hwpos.ne', Real.log_exp]
    linarith [Real.log_le_log hwpos hi]

#print axioms decay
#print axioms dating
end ClockWithin
