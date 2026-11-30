# Chapter 20 review reconciliation

The source-matched independent review in audits/post-recovery/adversarial-ch20-ch24-ch26.md covers every result against the pre-batch source. The table rechecks its conclusions against the current text, including the edited passage. This is a separate same-agent pass.

| Results | Rechecked proof and edge cases |
| --- | --- |
| 20.1–20.2 | Chapter 18, §18.1 supplies a Borel probability kernel. Monotone convergence gives countable additivity, and bounded tests give duality and narrow continuity without moments. The semigroup identity fixes the dual composition order, including time zero. |
| 20.3 | Chapter 18, Theorem 18.2 and §18.3 supply strong continuity and the norm generator. Commutation with the right difference quotient proves domain invariance. Contraction controls the left quotient. The two norm derivatives of the time-reversed semigroup product cancel, yielding uniqueness. The zero generator admits nonsmooth spatial data. |
| 20.4 | Chapter 13, Theorem 13.3 applies on compact space and interior time. Stopped gradients give an integrable martingale. Bounded convergence removes stopping and reaches both time endpoints. No smoothing or existence follows from verification. |
| 20.5–20.6 | Compact support bounds both Itô integrands under globally Lipschitz coefficients. Joint continuity follows from the synchronous estimate (18.1), path continuity and bounded convergence. For a time-dependent compact test, its time slices are also uniformly continuous in supremum norm. The initial term has a plus sign after integrating the time derivative by parts. Zero diffusion preserves a Dirac law, so a density cannot be assumed. |
| 20.7–20.8 | The test support controls the locally finite measure. Distributional differentiation puts the variable covariance inside the second derivative. For classical product derivatives the continuous residual must vanish by localized nonnegative bump tests. |
| 20.9 | Differentiate the mass on a compact cylinder and apply Gauss–Green to the spatial field at each time. Hunter's Theorem 1.46 gives exactly the integral of the divergence with the outward normal under the stated boundary and field regularity. The continuity equation supplies the minus sign. Whole-space probability conservation uses 20.2. |
| 20.10–20.11 | Chapter 15, §15.3 gives the linear OU solution. Substituting the moment ODEs into the Gaussian derivative verifies the forward equation. The explicit invariant variance and mean give zero current. Gaussian integration by parts gives the detector transform, including zero frequency and time zero. Direct differentiation verifies the elapsed-time equation without a C₀ assumption. |

The revised proof links the exact Gauss–Green statement in John K. Hunter, *Notes on Partial Differential Equations*, §1.12, Theorem 1.46, printed p. 17. This maps the invoked theorem, while the mass-balance derivation is original. [UC Davis notes](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf)

The numerical formulas are unchanged. Playback now restarts from the end, stops on reaching it and explicitly disables playback under reduced-motion preferences while keeping the manual slider available. The unit and routed results are retained separately. Exact theorem/page correspondences in the contextual Karatzas–Shreve and Evans books remain open.
