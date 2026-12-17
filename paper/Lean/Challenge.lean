/- The Clock Within. Independent proof targets. CC0 1.0.
   Lean 4.19.0 and Mathlib v4.19.0. No proof obligations are admitted here.
   A solution must inhabit each Prop for every finite index type. -/
import Mathlib.Analysis.Normed.Algebra.MatrixExponential
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.SpecialFunctions.Log.Basic

open Matrix
namespace ClockWithin

/-- A single midpoint candidate must work for every finite output space and
    every nonnegative matrix with unit column sums, all at once. -/
def LostPasts (ι : Type*) [Fintype ι] : Prop :=
  ∀ (x y : ι → ℝ) (ε : ℝ), (∑ j, x j) = (∑ j, y j) →
    (1 / 2 : ℝ) * ∑ j, |x j - y j| ≤ 2 * ε →
    ∃ z : ι → ℝ, z = (1 / 2 : ℝ) • (x + y) ∧ ∀ (κ : Type*) [Fintype κ] (P : Matrix κ ι ℝ),
      (∀ i j, 0 ≤ P i j) → (∀ j, ∑ i, P i j = 1) →
      ∀ i, |(P *ᵥ x) i - (P *ᵥ z) i| ≤ ε ∧ |(P *ᵥ y) i - (P *ᵥ z) i| ≤ ε

/-- The matrix exponential is Mathlib's power-series exponential. -/
def Dating (ι : Type*) [Fintype ι] [DecidableEq ι] : Prop :=
  ∀ (A : Matrix ι ι ℝ) (w x₀ : ι → ℝ) (lam a b t : ℝ),
    w ᵥ* A = (-lam) • w → 0 < lam → 0 < a → 0 ≤ t →
    (∀ i, 0 ≤ x₀ i) → (∑ i, x₀ i) = 1 →
    (∀ i, x₀ i ≠ 0 → a ≤ w i ∧ w i ≤ b) →
    let B := w ⬝ᵥ ((NormedSpace.exp ℝ (t • A)) *ᵥ x₀)
    0 < B ∧ max 0 (Real.log (a / B) / lam) ≤ t ∧ t ≤ Real.log (b / B) / lam

end ClockWithin
