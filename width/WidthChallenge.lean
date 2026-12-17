/- The Clock Within · Part A of the 0.289 bound. CC0 1.0.
   Lean 4.19.0 and Mathlib v4.19.0. -/
import Challenge

noncomputable section
namespace ClockWithin.Width

/-- The lower endpoint of the search interval is 1.4. -/
def L : ℝ := 7 / 5

/-- The upper endpoint of the search interval is 1.49. -/
def U : ℝ := 149 / 100

/-- The proposed strict width bound is 0.289 ticks. -/
def c : ℝ := 289 / 1000

/-- The numerator of the transfer factor is a quadratic. -/
def f (x : ℝ) : ℝ := 1 - (7 / 2) * x + x ^ 2

/-- This factor transfers the pole weight to the next level. -/
def d (x : ℝ) : ℝ := f x / (1 - x / 2)

/-- Level j runs at rate 4^j, so its scaled decay parameter is u divided by that rate. -/
def z (u : ℝ) (j : ℕ) : ℝ := u / 4 ^ j

/-- The full product measures the change in weight after one circuit of the loop. -/
def G (N : ℕ) (u : ℝ) : ℝ := ∏ j ∈ Finset.range N, d (z u j)

/-- The proposed lower weight is the product from level 2 through N−1, equal to 1 for N = 2. -/
def a (N : ℕ) (u : ℝ) : ℝ := ∏ j ∈ Finset.Ico 2 N, d (z u j)

/-- The proposed upper weight is the middle weight at the fastest level. -/
def b (N : ℕ) (u : ℝ) : ℝ := (1 - z u (N - 1) / 2)⁻¹

/-- For every N ≥ 2 the full product equals one somewhere strictly between 1.4 and 1.49. -/
def RootExists : Prop :=
  ∀ N : ℕ, 2 ≤ N → ∃ u : ℝ, L < u ∧ u < U ∧ G N u = 1

/-- At every positive u up to 1.49 the two proposed weights are positive and the width is below 0.289. -/
def UniformWidth : Prop :=
  ∀ N : ℕ, 2 ≤ N → ∀ u : ℝ, 0 < u → u ≤ U →
    0 < a N u ∧ 0 < b N u ∧ Real.log (b N u / a N u) / u < c

/-- Every N ≥ 2 has a root in the open interval at which the scalar width is strictly below 0.289. -/
def RootWithWidth : Prop :=
  ∀ N : ℕ, 2 ≤ N → ∃ u : ℝ, L < u ∧ u < U ∧ G N u = 1 ∧
    0 < a N u ∧ 0 < b N u ∧ Real.log (b N u / a N u) / u < c

end ClockWithin.Width
