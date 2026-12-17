# The Clock Within · Formal verification handoff

Original work offered under CC0 1.0. No outside review is implied. The short paper is frozen. Its PDF and TeX hashes appear in Short-SHA256.txt.

## What has compiled

The two targets in Challenge.lean are proposition definitions. This keeps the challenge free of proof placeholders. Solution.lean imports those exact definitions. A different prover can start from Challenge.lean alone and define two theorems inhabiting the same propositions.

* Page 4, **LostPasts**. For finite real vectors of equal total and half the sum norm at most twice the error, one vector z equal to their midpoint is chosen before any observation. Every entry for both inputs lies within the error of the corresponding entry for z for every nonnegative matrix with unit column sums. The matrix may even be rectangular. No positivity of the inputs is needed. A proof that a particular differential equation produces such matrices would be an additional step.
* Page 2, **Dating**. Given the left eigenvector, positive decay rate, positive lower weight, nonnegative time, unit nonnegative initial state and weight bounds on its support, the B defined by Mathlib's matrix exponential is positive and obeys both bounds, including the maximum with zero. The helper theorem decay proves the exponential identity from its power series. Supplying the ring's eigenvector and proving the uniform width are separate jobs.

The expected kernel dependencies for each theorem are propext, Classical.choice and Quot.sound. Read verification.txt for actual stdout. Lean 4.19.0 and Mathlib v4.19.0 were used. The compiler ran on the three source files in a fresh directory with the pinned Mathlib objects on LEAN_PATH. There was no submission. No Lean toolchain or dependency binaries are included.

## Reproduction

With a working Lean toolchain manager and network access for the dependencies, unpack and run from this directory.

    lake update
    lake exe cache get
    lake env sh verify.sh

The last step uses Lean directly and prepends the current directory to the module search path. With the exact Mathlib objects already on LEAN_PATH, use sh verify.sh directly. The original run used this latter method. The Lake bootstrap is supplied for convenience and was not the environment used for the recorded build.

## The next goal, expressly outside the completed Lean proofs

The strict width bound for all N ≥ 2 is a larger job. Separate three claims. A scalar inequality at a root is the easiest. Realizing the root and the eigenvector in the ring is next. Extracting the reading from the newest middle needs a further spectral and observability proof. Do not turn a conditional scalar bound into a statement of full observability.

### A. Prove the rounded constant without proving the sharp limit

This is a written route for the next prover. The companion's fine enclosure is a different goal. Let

    L = 7/5, U = 149/100, c = 289/1000
    f(z) = 1 − (7/2)z + z²
    d(z) = f(z)/(1 − z/2)
    z_j = u/4^j
    A_N = product of d(z_j) over 2 ≤ j < N
    P_N = (1 − z_(N−1)/2) A_N = a_N/b_N
    G_N = d(u) d(u/4) A_N

Use Finset.Ico for an empty product at N=2. For all 0 ≤ u ≤ U and j ≥ 2, have 0 ≤ z_j ≤ 3/32 and

    0 < 1 − (31/10)z_j ≤ d(z_j) ≤ 1.

All denominators there are positive. This follows by clearing 2−z in 1−d(z) = 2z(3−z)/(2−z). Set

    K(u) = d(z_2) d(z_3) d(z_4) (1 − (31/30)z_4).

Prove P_N ≥ K(u) > 0. For N ≥ 5, induct downwards on the left index i of the product from i through N−1. The terminal factor 1−z_(N−1)/2 is at least 1−(31/30)z_(N−1). Each step uses

    d(z_i)(1−(31/30)z_i) ≥ 1−(31/30)z_(i−1)

since z_(i−1) = 4z_i. Stop at i = 5, leaving three explicit factors. For N = 2, 3, 4 use P_N ≥ P_5. Indeed P_(N+1)/P_N = f(z_N)/(1−2z_N) ≤ 1.

At L, G_N ≤ d(L)d(L/4) < 1. At U, G_N ≥ d(U)d(U/4)K(U) > 1. Both first factors are negative there. Continuity and the intermediate value theorem give a root in (L,U). Uniqueness is unnecessary for this goal.

For each of the four factors of K at u, prove it is at least the chord from its value 1 at zero to its value at U. For d this follows because (1−d(z))/z = 2(3−z)/(2−z) increases, with zero handled separately. Apply monotonicity and concavity of log to each chord with weight u/U and add. This gives

    log P_N(u) ≥ log K(u) ≥ (u/U) log K(U).

Finally K(U) times the degree-five Taylor lower sum for exp(cU) exceeds one by more than 0.00027. Therefore log K(U) > −cU, and for u>0,

    log(b_N/a_N)/u = −log P_N(u)/u < c.

The file rational_289.py checks the three fixed comparisons in fractions. In Lean use norm_num or rational inequalities and the nonnegative exponential series. No numerical logarithm, eigenvalue computation, infinite product or 26-level cutoff is necessary for this goal.

### B. Connect it to Dating

Index levels slowest first by j in Fin N with rate 4^j. The successor is j−1, wrapping zero to the fastest. Use two coordinates per index. Normalize the fastest S weight to one. Use the recurrence on page 2 and close the cycle with G_N(u)=1. Check the row identity for both types of coordinate by expanding the sparse columns. Bound the old S weights by the monotonicity of their positive products. For two successive old middle weights the ratio is f(z)/(1−2z) ≤ 1. The empty newest pair contributes nothing to the initial support. Invoke dating and shorten its interval using A. Handle N=2 explicitly as a boundary test.

### C. Review separately

Ask one person to check the model-to-formula translation before showing them the proof. Ask another to build the files in an empty directory using the pinned versions. Inspect the types, especially the quantifier order on z and P and the support condition. Require a clean build, the axiom reports and a list of any extra hypotheses. If everyone uses the same model transcription, successful builds cannot discover a shared transcription mistake.

The sharp supremum, minimum twin counts, real-data stability and local reconstruction are not covered by the two Lean results.
