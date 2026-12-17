# The Clock Within

**How much can one part of a growing loop work out about the loop's own past?**

Picture a ring of water tanks. Now and then someone adds a new, empty tank. You live inside the newest one and missed the moment it joined. Can you tell how long ago that was?

In the model studied here, yes, within limits:

- **You can date it.** With exact readings taken over a stretch of time, one slowly fading quantity places the newest addition inside an interval narrower than 0.289 ticks, however many levels the loop has. A tick is the newest level's own unit of time. The observer must also know the loop's current rates and wiring. Reading errors widen the interval and can remove its upper end.
- **You can be fooled.** Two different histories can look exactly alike to that part at one moment.
- **Some pasts are lost.** Once two histories are close enough for a given reading error, no amount of waiting is guaranteed to separate them.

**This is a research draft. No outside expert has reviewed it.** We found no direct match in earlier work and make no claim to be first.

## Read it

- [The four-page paper](paper/Clock-Within.pdf)
- [The longer companion](paper/Clock-Companion.pdf), with proofs, experiments, failures and sources
- [Questions for a reader](paper/REVIEW.md). A counterexample, a missing condition or an earlier source would all help.

## What has been checked, and how

| Claim | Status |
|---|---|
| Two close states with equal totals stay within the reading error of one shared midpoint state (paper, page 4) | **Checked in Lean**, for any flow that moves stock without creating or losing any. That the loop is such a flow is proved on paper |
| The age interval follows from a fading weighted sum (paper, page 2) | **Checked in Lean**, with that sum and its bounds given as assumptions |
| The loop has such a sum, with a width below 0.289 at every size | Proved on paper |
| The newest middle's record is enough to find it | Proved on paper |
| Identical snapshots from different histories | Proved on paper, with a rounded numerical example |
| Four levels are the fewest for that, starting from rest | Proved on paper |
| The worked examples and noise tests | Run only |

Lean has **not** checked the whole paper. The [Lean statements](paper/Lean/Challenge.lean) and [proofs](paper/Lean/Solution.lean) are short. This repository rebuilds them on every push.

## Credit and license

One person proposed the model and directed the research. AI assistants worked on the mathematics, the code and the text. Original material is released under [CC0 1.0](LICENSE). Use it however you like.
