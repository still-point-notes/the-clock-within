# The clock within

Read Clock-Within.pdf first. This is a frozen four-page manuscript. It has not been reviewed by an outside expert. The technical companion preserves the earlier calculations and reported failures. Pages 24–27 give the sharp width, scale cancellation, adaptive test and sources. Pages 28–30 address the minimum level counts and additional sources. A reference to a page means the printed page number. The original material is offered under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Third-party works and dependencies keep their own terms.

One person proposed the model and directed the research. The model led to the pendulum, then the whip and then the pin. AI assistants helped with proofs, calculations and text. Neon and the Claude team refer to other AI systems. Agreement among assistants does not establish priority or substitute for independent specialist review.

## Main checks

- Run python empty_twins.py for the two printed histories. The decimals are an illustration, not the existence proof. Run python minimum.py for the exact matrix resolvents and polynomial sign brackets with SymPy 1.14.0. The global injectivity proof is written out on companion pp. 28–29.
- See Lean/Lean-Plan.md and Lean/verification.txt for the two checked claims. Lean proves the midpoint result on page 4 and the age implication on page 2 under the given eigenvector and support hypotheses. No claim of full formal verification is made. The width plan is unformalized. Check the frozen paper and source against Short-SHA256.txt.

- Run python sharp_width.py for the rational certificate bounding the limiting width and an illustrative table. Only Python's standard library is needed. The inequalities use exact fractions. The finite table uses rounded logarithms.
- Run python local_check.py for the two-stock example of loss and the common gain calculation. It requires NumPy and SciPy. The exact twins with all arrivals empty are proved on page 3 of the short note by the implicit function theorem. The older numerical crossing with one preload in the companion is a different pair.
- Run python check_constants.py for the conservative filter norm certificate. Its last printed value is an unrelated check left from the development version.
- The exact false agreement is checked in the first lines of gap.py. The rest uses normalized integrals to evaluate the distance from outside mixtures at finite deadlines. All positive mixtures must have a common start in this example.

## Technical companion

- history.py uses ideal local derivatives, 110 decimal digits and seed 47351. Logs indexing, first and updated preserve development failures. The history log is the last corrected run on those same cases.
- memory.py implements the earlier closed and proportional-feed bounds and signed probes. Its widest interval uses the conservative proof, rather than the sharper sealed-loop result. two.py and pairs.py examine the previous gap.
- blur.py and horizon.py use floating-point numerical methods. twin.py and split_check.py use rational arithmetic for the stocked example. extra.py and waiting.py give the separate pole and repeated-reading examples.
- Plans.md describes the initial checks only. The same assistant generated the synthetic examples and analysis. These are development runs, not outside replication.

## Build

Unpack to one directory. The calculations used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0 and Matplotlib 3.10.8. For consistent timings use OPENBLAS_NUM_THREADS=1 and MPLBACKEND=Agg. Run each script by name. draw_ring.py and figure.py regenerate Ring.pdf and Fading.pdf. Both figures are included. Run pdfLaTeX twice on each .tex file to build the PDFs. No internet connection is required after installing the dependencies. Floating-point results can vary slightly.
