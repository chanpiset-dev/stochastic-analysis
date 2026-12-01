# Source ledger

## Chapter 1 — Measure theory

Terence Tao, *An Introduction to Measure Theory*, [author-hosted preliminary version](https://terrytao.wordpress.com/wp-content/uploads/2012/12/gsm-126-tao5-measure-book.pdf), AMS GSM 126. The citations support contextual comparison. The proofs are in-book derivations. The [locator record](audits/global-review/final-g2/TAO-LOCATORS.md) identifies newly verified and retired exact references and preserves the historical PDF fingerprint.

| Chapter result | Tao locator | Correspondence |
|---|---|---|
| 1.1 | §§1.2 and 1.4 | Independently proved countable set identities underlying the closure discussion. |
| 1.2 | §1.4 | Same generation by intersection. |
| 1.3 | §1.4 | Euclidean Borel generators. Our countable rational half-open box formulation is proved explicitly. |
| 1.4 | §1.4 | Standard measure properties. |
| 1.5 | §§1.2 and 1.4 | Abstract continuity and Euclidean companion. Decreasing continuity requires finite initial measure. |
| 1.6 | §1.7 | Related cover construction. Our covering-cost proposition separates the outer-measure axioms from the premeasure application. |
| 1.7 | §1.7 | Same splitting criterion and complete extension. |
| 1.8 | §1.7, Theorem 1.7.8 (Boolean-algebra extension) | Tao starts from a Boolean algebra. Our countably covering ring extension and finite-cover uniqueness are established independently. |
| 1.9 | §1.7, Lemma 1.7.14, printed p. 200 (Boolean-algebra monotone class) | Related monotone-class theorem for a Boolean algebra. Our pi–lambda statement and proof are separate. |
| 1.10 | §§1.2 and 1.7 | Euclidean volume and premeasure counterpart. Our half-open grid and compact approximation proof is independent. |
| 1.11 | §§1.2 and 1.7 | Related characterization of completed Lebesgue measure and general extension input. Chapter 1 constructs the Borel restriction first. |
| 1.12 | §1.4 | Completion and its sandwich description. |
| 1.13 | §1.2, Proposition 1.2.18 (Vitali construction) | Same rational-translation nonmeasurability argument. |
| 1.14 | §1.4 | Measurable-function definition and generator criterion. |
| 1.15 | §1.4 | Algebraic operations and countable limit closure, with our explicit extended-real convention. |
| 1.16 | §1.4 | Finite partition case of the atomic-space characterization. |
| 1.17 | §§1.3 and 1.4 | Simple approximation and abstract extension. Our explicit capped dyadic sequence is independently derived. |
| 1.18 | §1.4, Exercise 1.4.38, printed p. 103; §2.3 for probability context | Same pushforward formula in the change-of-variables exercise. §2.3 supplies probability context. |
| 1.19 | §§1.4 and 1.7 | Completion and outer-measure compatibility. Our proof identifies the box-ring construction using Borel envelopes. |

## Appendix A — Real analysis

Source inspected: Jiří Lebl, *Basic Analysis I: Introduction to Real Analysis*, version 6.3, source release commit `00f5a8635cfba0d908cd95da53068572f30687b1`. The revision and source line locators identify the inspected statements without assuming identical numbering across editions.

| Appendix results | Versioned source locator | Verification and proof classification |
|---|---|---|
| A.1–A.2 | [Sequences and convergence](https://github.com/jirilebl/ra/blob/v6.3/ch-metric.tex#L1522), including `mslimisunique` | Metric definitions, uniqueness and convergence-implies-Cauchy verified. Original proofs. |
| A.3–A.4 | [Limit superior and inferior](https://github.com/jirilebl/ra/blob/v6.3/ch-seq-ser.tex#L1764), `subseqlimsupinf:thm` and `liminfsupconv:prop` | Bounded case and subsequential limits verified. Original tail construction. |
| A.5 | [Cauchy criterion](https://github.com/jirilebl/ra/blob/v6.3/ch-seq-ser.tex#L2803-L2805) | Real Cauchy completeness verified. Original proof using a convergent subsequence. |
| A.7–A.9 | [Completeness and compactness](https://github.com/jirilebl/ra/blob/v6.3/ch-metric.tex#L1949), `mscompactisseqcpt` and the Heine–Borel result | Open-cover and sequential equivalence and Euclidean criterion verified. The source gives the total-boundedness criterion as exercise `mstotbound` with a complete ambient space; the appendix supplies an intrinsic proof. |
| A.10–A.11 | [Pointwise and uniform convergence](https://github.com/jirilebl/ra/blob/v6.3/ch-seq-funcs.tex#L339) and [Interchange of limits](https://github.com/jirilebl/ra/blob/v6.3/ch-seq-funcs.tex#L536) | The uniform Cauchy criterion is stated for arbitrary domains. The source continuity result has a real-subset domain; the appendix proves the metric-domain extension. |
| A.6 and A.12 | Finite geometric sum and powers on a compact interval | Examples independently derived and checked algebraically. |

## Appendix C — Ordinary differential equations

| Appendix results | Versioned source locator | Verification and proof classification |
|---|---|---|
| C.1–C.2 | Lebl, *Basic Analysis I*, v6.3, [Fixed point theorem](https://github.com/jirilebl/ra/blob/v6.3/ch-metric.tex#L3411), result `thm:contr` | Definitions, hypotheses, existence and uniqueness verified. Original proof includes the explicit geometric tail estimate. |
| C.3–C.4 | Lebl, *Basic Analysis I*, v6.3, [Picard's theorem](https://github.com/jirilebl/ra/blob/v6.3/ch-metric.tex#L3497). Lebl, *Notes on Diffy Qs*, [systems theorem](https://github.com/jirilebl/diffyqs/blob/f8ff206f7d991840dc9b5f9b1f5c7c606c48776f/ch-systems.tex#L487), result `sys:picardthm`. | Inspected the scalar state-Lipschitz statement and the systems statement under continuous partial derivatives. The appendix supplies an independent proof for vector fields with a direct Lipschitz assumption and explicit step bounds. |
| C.5 and C.9 | [Scalar examples](https://github.com/jirilebl/ra/blob/v6.3/ch-metric.tex#L3524) | The two initial value problems match the inspected examples. Picard polynomials and their error formula are independently derived. |
| C.6–C.8 | Integrating factor and compact-tail continuation arguments in the manuscript | Original proofs. No external theorem-number or page correspondence claimed. |

## Chapter 2 — Lebesgue integration

These contextual locators refer to the Tao preliminary version identified in Chapter 1. Any page numbers refer to printed pages.

| Chapter results | Tao locator | Correspondence |
|---|---|---|
| 2.1–2.3 | §§1.3 and 1.4 | Same common refinement and supremum construction. Chapter 2 uses only finite-valued simple minorants. |
| 2.4–2.6 | §1.4, including Corollary 1.4.47, printed p. 110 (Fatou) | Monotone convergence and Fatou. Nonnegative additivity and countable summation follow here from monotone convergence. |
| 2.7–2.9 | §1.4, including Theorem 1.4.49, printed p. 111 (dominated convergence) | Absolute integrability and dominated convergence. The manuscript explicitly handles measurable representatives in a possibly incomplete space. |
| 2.10 | §1.3 | Riemann comparison, here proved using measurable step bounds and completeness. |
| 2.11–2.13 | §1.7, including Proposition 1.7.11 and Theorem 1.7.15 | Product sigma-algebra and Tonelli on the product sigma-algebra before completion. The manuscript constructs product measure directly by section integration. |
| 2.14 | §1.7, including Theorem 1.7.21, printed pp. 204–205 (complete-space Fubini) | Signed Fubini and the need for absolute integrability. Chapter 2 states the product-measurable case and proves the counting-measure counterexample independently. |
| 2.15 | §1.4, Exercise 1.4.38(ii), printed p. 103 | Change of measure by pushforward. The independently written proof treats the nonnegative case and the integrability equivalence. |

## Appendix B — Functional analysis

Cross-checked against mathlib source pinned to revision 02a839bc624a28155c9f37ede1e7945c955633f4. These are source correspondences to the mathematical claims, with original proofs in the appendix. No Lean certification of the manuscript is claimed.

| Results | Inspected source locator | Scope |
|---|---|---|
| B.1–B.4 | [MeanInequalities.lean](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/MeasureTheory/Integral/MeanInequalities.lean#L202) \`lintegral_mul_le_Lp_mul_Lq\` and \`lintegral_Lp_add_le\`. [Complete.lean](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/MeasureTheory/Function/LpSpace/Complete.lean#L387) \`Lp.instCompleteSpace\`. Tao preliminary version, §1.3, provides contextual reading on the Lebesgue integral and integrable functions. | Verified finite Hölder and Minkowski counterparts and completeness. The appendix directly proves real-valued results and also treats the endpoint inequalities separately. |
| B.5–B.7 | [Projection/Basic.lean](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean#L164) \`starProjection_inner_eq_zero\` and \`starProjection_minimal\`. | Verified orthogonality and minimum distance. Bilinear identities are derived independently. |
| B.8 | [Dual.lean](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Analysis/InnerProductSpace/Dual.lean#L133) \`InnerProductSpace.toDual\`. | Verified Fréchet–Riesz as an isometric representation. Our real-valued specialization proceeds directly from projection onto the kernel. |

## Appendix D — Partial differential equations

| Results | Inspected source locator | Correspondence |
|---|---|---|
| D.1, D.3 | Lebl, *Notes on Diffy Qs*, revision f8ff206f7d991840dc9b5f9b1f5c7c606c48776f, [heat equation and Dirichlet modes](https://github.com/jirilebl/diffyqs/blob/f8ff206f7d991840dc9b5f9b1f5c7c606c48776f/ch-fourier-and-pde.tex#L3364), lines 3579–3624 | Verified the eigenvalues and exponential factors. The appendix derives the norm of a single mode. |
| D.2, D.4–D.5 | Independent proofs via elementary differentiation and compactness | The manuscript proves the interval Poisson formula and weak maximum principles with explicit regularity and boundary hypotheses. |
| D.6–D.8 | [Gaussian transform](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Analysis/SpecialFunctions/Gaussian/FourierTransform.lean#L200) and [Fourier inversion](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Analysis/Fourier/Inversion.lean#L175), pinned mathlib revision | Verified Gaussian and inversion counterparts after accounting for the source's frequency normalization. The appendix independently verifies the heat equation and uniform approximation by the Gaussian, then derives Schwartz inversion. |

## Chapter 3 — Probability spaces and random variables

| Results | Inspected source locator | Correspondence |
|---|---|---|
| 3.1–3.3 | §§1.4, 1.7 and 2.3, including Exercise 1.4.38 and Theorem 1.7.9 | Probability, pushforward integration and Lebesgue–Stieltjes construction. Chapter 3 constructs probability laws directly with a generalized inverse. |
| 3.4–3.6 | §1.4, abstract integration and the integral bound | Markov's inequality; Chebyshev follows by applying it to the squared deviation. Covariance algebra is derived independently. |
| 3.7–3.9 | [mathlib `IndepSets.indep`](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/Independence/Basic.lean#L487); Tao preliminary version, §1.7, Proposition 1.7.11 and Theorem 1.7.21 (product integration context) | Generator extension and factorization context. The finite-family proof uses successive lambda-system extensions. |
| 3.10–3.12 | [mathlib `stdGaussian_map`, `multivariateGaussian` and `covarianceBilin_multivariateGaussian`](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/Distributions/Gaussian/Multivariate.lean#L125) | Verified orthogonal invariance, Gaussian construction and covariance expressions, including positive semidefinite matrices. The manuscript proves uniqueness by comparing Gram factors. |

## Chapter 4 — Modes of convergence

| Results | Inspected source locator | Correspondence |
|---|---|---|
| 4.1–4.4 | §§1.4 and 1.5, including Exercise 1.4.44 (summability direction) | Convergence modes, CDF criterion and Borel–Cantelli summability. The independent-events converse and subsequence argument are proved in the manuscript. |
| 4.5–4.6 | §1.5, Definition 1.5.11 and Theorem 1.5.13, printed pp. 126 and 128 | Uniform integrability and mean convergence; Chapter 4 specializes to probability spaces. |
| 4.7–4.8 | [mathlib \`strong_law_ae_real\`](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/StrongLaw.lean#L598) | The inspected law assumes pairwise independence and identical distributions. The chapter proves the mutual independence case using the maximal bound, truncation and summation by parts. |
| 4.9–4.11 | [mathlib \`tendstoInDistribution_inv_sqrt_mul_sum\`](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/CentralLimitTheorem.lean#L89), [normal characteristic function](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/Distributions/Gaussian/Real.lean#L483) | Verified the centered unit-variance CLT and Gaussian characteristic function. The manuscript directly proves the tight-subsequence and uniqueness steps it uses. |

## Appendix E — Numerical analysis and Monte Carlo

| Results | Inspected source locator | Correspondence |
|---|---|---|
| E.1–E.2 | [mathlib \`strong_law_ae_real\`](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/StrongLaw.lean#L598) and the Chapter 4 source crosswalk | Verified the law used for consistency. The estimator identities and variance benchmark are derived from the preceding textbook results. |
| E.3–E.4 | [mathlib \`tendstoInDistribution_inv_sqrt_mul_sum\`](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/CentralLimitTheorem.lean#L89) | Verified the limiting law input. The sample-variance identity and asymptotic coverage proof are derived independently. |
| E.5–E.6 and simulation | Original proofs and the repository's shared \`rng\` implementation in \`assets/scientific.js\` | Algebraic bias and error bounds; exact documented finite-state recurrence for reproducibility. |

## Chapter 5 — Conditional expectation

The inspected declarations below are pinned to mathlib revision 02a839bc624a28155c9f37ede1e7945c955633f4. The textbook proofs are independent.

| Results | Source locator | Correspondence |
|---|---|---|
| 5.1 | [RadonNikodym.lean](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/MeasureTheory/Measure/Decomposition/RadonNikodym.lean#L26), absolute continuity and density identity | The chapter constructs the density by real Hilbert representation in the finite case and a common finite partition in the sigma-finite case. |
| 5.2–5.4 | [ConditionalExpectation/Basic.lean](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/MeasureTheory/Function/ConditionalExpectation/Basic.lean#L221), integral characterization, uniqueness, linearity, tower and order | The chapter derives these in a probability space and proves the integrable multiplier extension by clipping. |
| 5.5 | [CondJensen.lean](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/MeasureTheory/Function/ConditionalExpectation/CondJensen.lean#L212), `ConvexOn.map_condExp_le_univ` | Related conditional Jensen theorem. The real scalar proof uses countably many supporting affine functions. |
| 5.6–5.8 | Original exposition using the integral test and Chapter 2 Tonelli–Fubini | Conditional factorization, a joint-density formula and the filtration definitions. |

## Chapter 6 — Stochastic processes and martingales

| Results | Inspected source locator | Correspondence |
|---|---|---|
| 6.2–6.5 | [mathlib martingale definitions](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/Martingale/Basic.lean) and [bounded optional sampling](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/Martingale/OptionalSampling.lean#L142) | Direct definitions and bounded discrete specialization. The chapter proves sampling by predictable increments. |
| 6.6 | Original first-crossing and layer-integral proof | Weak and strong Doob bounds for nonnegative discrete submartingales. |
| 6.7–6.8 | [mathlib upcrossing estimate](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/Martingale/Upcrossing.lean#L672) and [bounded submartingale convergence](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/Martingale/Convergence.lean#L189) | Same integrable upcrossing bound and almost sure convergence input. The proof here upgrades convergence by Chapter 4 uniform integrability. |

## Chapter 7 — Random walks and diffusive scaling

| Results | Inspected source locator | Correspondence |
|---|---|---|
| 7.1–7.3 | Independent sign counting and covariance calculation, using the product law in Chapter 3 | Original proofs of the discrete mass law and exact interpolation variance. |
| 7.4 | [mathlib centered unit-variance central limit theorem](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/CentralLimitTheorem.lean#L89), also cross-checked for Chapter 4 | The scalar CLT supplies block limits. Joint convergence via generalized inverses and deterministic interpolation is proved separately. |
| 7.5–7.7 | [mathlib Kolmogorov moment condition](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/Process/Kolmogorov.lean#L16) | Related increment-moment condition. The chapter independently establishes a uniform fourth moment and proves compact containment in the uniform path topology. |

## Chapter 8 — Construction of Brownian motion

| Results | Inspected source locator | Correspondence |
|---|---|---|
| 8.1–8.2 | [mathlib Gaussian projective family](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/BrownianMotion/GaussianProjectiveFamily.lean#L145); Tao preliminary version, §2.4, Theorem 2.4.3 (inner-regular finite-coordinate extension) | The covariance kernel and inner-regular cylinder extension match. The chapter proves the real-coordinate specialization. |
| 8.3–8.4 | [mathlib Brownian laws and covariance](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/BrownianMotion/Basic.lean#L104) and the related moment condition recorded for Chapter 7 | Gaussian increment laws and covariance. The continuity and path measurability arguments are developed in the chapter. |
| 8.5–8.7 | Original derivations from centered Gaussian covariance, uniform compactness and the finite-dimensional limits from Chapter 7 | Exact dyadic refinement, bridge independence and convergence of the interpolated symmetric walks. |

## Chapter 9 — Brownian path regularity

The increment and covariance inputs were inspected in [mathlib Brownian motion declarations](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/BrownianMotion/Basic.lean#L104). Scaling uses uniqueness of path law. The Hölder threshold, exclusion of finite right derivatives, deterministic-partition estimates and total variation are independently proved using the Gaussian increment laws and the dyadic and convergence methods already established in Chapters 4 and 7–8.

## Chapter 10 — Markov properties and first passage

| Results | Inspected source locator | Correspondence |
|---|---|---|
| 10.1–10.3 | [mathlib `IsStoppingTime`](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/Process/Stopping.lean#L74) and [Brownian independent increments](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/BrownianMotion/Basic.lean#L167) | Stopping and increment inputs verified. The usual-filtration and stopping-time independence are proved independently. |
| 10.4–10.6 | Original proofs from Chapter 8 Gaussian laws and the strong Markov property in this chapter | Reflection CDF and density, return to neighborhoods, transience, and point polarity. Occupation estimates are derived directly. |

## Chapter 11 — Brownian martingales and occupation

The underlying Gaussian increment laws and independence were verified in [mathlib Brownian motion](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/BrownianMotion/Basic.lean#L104). The bounded discrete sampling input is in the Chapter 6 source table. The polynomial and exponential examples, continuous sampling under domination, occupation formula and local time approximation are proved independently from these inputs and the preceding textbook chapters. The local time construction uses neither the Itô integral nor Tanaka's formula.

## Chapter 12 — The Itô integral

The predictable sigma-algebra was checked against mathlib [predictable](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Probability/Process/Predictable.lean#L51), whose half-line generators give the finite-interval version by differences and restriction. The Brownian independence input is documented in Chapter 10 and the maximal inequality in Chapter 6. The proofs of density, step isometry, uniform extension, random stopping and localization here are independent derivations from those inputs and Appendix B.

## Chapter 13 — Itô's formula

The Brownian covariance and independent increment inputs are documented in Chapters 8 and 10. The predictable process and Itô isometry inputs are documented in Chapter 12. The fixed-level occupation and local time approximation used for Tanaka's formula are established in Chapter 11. Weighted quadratic increments, the multidimensional Taylor argument and the Tanaka limit are derived in the manuscript from these results.

## Chapter 14 — SDE theory

The Picard and integral Grönwall inputs are established in Appendix C. For comparison, the pinned mathlib [differential Grönwall theorem](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Analysis/ODE/Gronwall.lean#L112) was inspected at its continuity and one-sided slope hypotheses. The chapter applies Appendix C's integral inequality, whose differentiable integral majorant is the comparison function. The Itô isometry and maximal estimates are established in Chapters 6 and 12, and the product formula in Chapter 13. The contraction, stopped estimates, projection argument and moment benchmark are derived explicitly in Chapter 14.

## Appendix F — Advanced Brownian motion

The local time normalization and Tanaka input are documented in Chapters 11 and 13. Gaussian increments, Brownian scaling and reflection are documented in Chapters 8–10. The three arcsine laws are proved directly from those inputs, with the positive occupation distribution obtained from a bounded resolvent calculation and uniqueness of moments on a compact interval.

## Chapter 15 — Classical SDEs

The covariance characterization and square roots of positive semidefinite matrices are established in Chapter 3. The independent Brownian increment input was inspected at the pinned mathlib source in Chapters 8 and 10, and the stochastic product and uniqueness inputs are documented in Chapters 13 and 14. This manuscript derives the integrating-factor formula, joint laws, stationary Gaussian and bridge endpoint directly from those inputs.

## Chapter 17 — Measure changes

The predictable integral, martingale and product formula ingredients are documented in Chapters 6, 12 and 13. Brownian increment and covariance sources are identified in Chapters 8 and 10. Novikov's sufficient condition is proved by scaling and Hölder, Girsanov by the exponential characteristic martingale, the Cameron–Martin dichotomy by a density and dyadic energy argument, and the Stratonovich identity by Chapter 13's increment estimate.

## Chapter 18 — Markov semigroups

The manuscript uses the independent Brownian increment input documented in Chapters 8 and 10, the Gaussian covariance characterization of Chapter 3, and the Itô and pathwise uniqueness estimates in Chapters 13–14. It derives kernel measurability, the restart property, the stated sufficient Feller conditions, generator inclusion and Dynkin's identity from those results. The convolution example follows from addition of independent Gaussian vectors.

## Chapter 16 — Numerical SDEs

The isometry, Itô formula and stopped moment input are documented in Chapters 12–14. The exact OU solution is in Chapter 15, and Appendix E develops coupling and exact-error benchmarks. The Euler, Milstein, weak-order and stability arguments are original derivations from those inputs. The weak estimate explicitly assumes bounded propagated derivatives of the test and does not assert that property for arbitrary tests.

## Chapter 19 — Brownian motion and the heat equation

| Results | Inspected source or proof input | Correspondence and status |
|---|---|---|
| 19.1, 19.10–19.11 | Pinned mathlib [integral_gaussian](https://github.com/leanprover-community/mathlib4/blob/02a839bc624a28155c9f37ede1e7945c955633f4/Mathlib/Analysis/SpecialFunctions/Gaussian/GaussianIntegral.lean#L210) at parameter 1, and the heat normalization and approximation in Appendix D | Gaussian integral checked. The PDE identity, distributional initial value and derivative estimates are proved directly. |
| 19.2–19.9 | Gaussian covariance and Brownian increments verified in Chapters 3 and 8, and product and generator identities proved in Chapters 13 and 18 | Independent verification of the kernel semigroup, initial convergence, scaling, process representation, and the stated limits. |
| 19.12–19.17 | Itô verification in Section 19.4, Appendix D bounded-cylinder maximum principle, and Appendix E elementary sampling identities | Independent uniqueness, stability and sampling estimates, mass conservation, comparison and decay. |
| Retained further reading | Lawrence C. Evans, *An Introduction to Stochastic Differential Equations*, v1.2, Chapters 3 and 6 A–B, verified in the [university-hosted notes](https://www.math.uh.edu/~sanders/Math3338/LawrenceEvans-SDE-course.pdf); Peter Mörters and Yuval Peres, *Brownian Motion*, §7.4, verified in the [author-hosted copy](https://www.mi.uni-koeln.de/~moerters/book/book.pdf#page=225). | Contextual Brownian and boundary comparisons. The whole-space heat proofs use the in-book premises above. |

## Chapter 27 — Abstract market models

The finite-state theorem is proved here by Euclidean projection onto the subspace of terminal gains and separation from the probability simplex. The continuous example uses the geometric diffusion of Chapter 15, the constant Brownian drift change of Chapter 17, and the step-integral construction established in Chapter 12. Its equivalence and no-arbitrage result is restricted to the stated bounded gain class.

## Chapter 23 — offline completion
Original derivations from Chapter 14 (global Lipschitz SDE and moment estimates), Chapter 18 (Markov semigroup), Chapter 20 (current), and Chapter 15 (OU solution). The cutoff and synchronous coupling arguments are proved in the chapter. The active mapping uses the named in-book results. The unspecified historical external edition/page comparison is retired.

## Chapters 28–30 — Batch 4

| Results | Verified in-book inputs and proof status |
| --- | --- |
| 28.1–28.4 | Theorem 27.3 supplies the finite-state model and separation argument. Theorem A.8 and Theorem B.7 give compactness and orthogonal projection. The matrix argument and examples derive the stated replication conclusions directly. |
| 29.1–29.3 | Chapter 15 gives the geometric diffusion. Proposition 11.1 gives Gaussian exponential moments, and the proof of Theorem 11.2 bounds the Brownian maximum. Theorem 13.3 gives stopped Itô. Theorem 5.5, Theorem 11.2 and Theorems 12.5 and 12.7 give Jensen, bounded sampling, the isometry and localization. The chapter derives the PDE, uniqueness, replication identity and quadratic moment directly. |
| 30.1–30.3 | Proposition 5.3 and Theorem 6.5 give conditional-expectation and stopped-process inputs. Corollary 13.4 and Theorem 12.5 supply the exponential identity and square-integrable approximation for the cross-expectation proof. Theorem 12.7 gives the local stochastic integral used in the discussion. The envelope proof and examples are in-book derivations. |

Chapter-level evidence is in audits/integration-batch4/. These proofs use the mapped in-book results. Unspecified historical external comparisons are retired as active mappings.

## Offline autonomous audit, first batch

The audit reconstructed the revised proofs against their in-book prerequisites. Existing external locators retain their historical status. The audit workspace contains no external reference volumes for a fresh edition- and page-level check. The new Corollary 3.13 derives independence of jointly Gaussian blocks from Corollary 3.9 and Theorem 3.12. The open-interval comparison in Appendix A derives total boundedness from Theorem A.8 and Corollary A.9. The unbounded stopping example in Chapter 6 uses independent fair tosses and Theorem 6.5. All three additions are original in-book arguments.

The Brownian foundations audit uses the new Corollary 3.13 in the dyadic-refinement and bridge arguments of Chapter 8. Its truncated fourth-moment computation uses Proposition 3.11. The first-passage infinite-mean argument uses Equation 10.1 and Tonelli. The grid occupation limit uses continuous paths and no occupation time at fixed boundary levels. These proofs were verified against the in-book inputs. For Chapters 7–11 the named in-book and pinned mappings above are the active records. The vague historical edition/page comparison is retired.

Chapter 12 now proves the local stopping identity used by Chapters 13 and 14. The proof compares cutoff integrals using Proposition 12.6. Appendix C’s remainder benchmark uses the in-book integral Taylor remainder. The new Chapter 17 pathwise likelihood statement follows from the Chapter 12 isometry and limits of step-integral functions on continuous path space. Chapter 18’s conditional-expectation step uses Theorem 18.1 and Fubini. Existing external locators retain their historical status.

The later offline revisions were reconstructed against the preserved in-book proofs. The Chapter 2 diagonal example uses its measurable-section definitions. Chapter 22’s weighted kernel measurability uses Theorem 18.1 and bounded convergence. Chapter 25’s conditional transform uniqueness uses the Bernstein argument in Appendix F and the absorption step uses bounded sampling and conditional Fatou. Chapter 29’s integrable supremum follows from Chapter 11. The historical request for exact locators in unspecified external references is retired. The preceding named in-book dependencies remain active.

## Chapters 20–22 — integration Batch 2

| Result | Inspected source and correspondence | Proof status |
| --- | --- | --- |
| 20.1–20.8, 20.10–20.11 | Chapter 18 §§18.1–18.3 for kernels and the generator, Chapter 13 Theorem 13.3 for stopped Itô, and Chapter 15 §15.3 for OU moments | Original derivations of the evolution and adjoint formulas. Gaussian detector transform proved in Example 20.11. |
| 20.9 | John K. Hunter, *Notes on Partial Differential Equations* (UC Davis online notes), §1.12, Theorem 1.46, printed p. 17 | Exact match for the Gauss–Green input on a bounded open set with C¹ boundary and a C¹ spatial vector field. The continuity equation gives the mass-balance sign. [UC Davis notes](https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf) |
| 21.1–21.7 | Chapter 13 Theorem 13.3 for the stopped square and coordinate identities, Appendix D Proposition D.2 for the same interval Poisson problem after translation and division by D, and Chapter 18 Theorem 18.1 for finite-sample transition expectations | Original derivation of occupation and exit representations, including killed-operator Borel measurability. |
| 22.1–22.7 | Chapter 13 §§13.2–13.3 for Itô and products, Chapter 18 Theorems 18.1–18.2 for weighted-kernel inputs, Theorem 21.6 for compact exhaustion, and Chapter 19 §19.9 for the Fourier benchmark | Original weighted verification, semigroup and counterexample arguments. The stated domain and regularity conditions delimit the claims. |

The contextual references are Karatzas and Shreve, *Brownian Motion and Stochastic Calculus*, 2nd ed., Springer, [Brownian Motion and Partial Differential Equations, pp. 239–280](https://link.springer.com/book/10.1007/978-1-4612-0949-2), and Evans, [*An Introduction to Stochastic Differential Equations*](https://doi.org/10.1090/mbk/082), AMS, 2013, and [*Partial Differential Equations*](https://math.berkeley.edu/~evans/), 2nd ed., AMS, 2010. The verified chapter range and book-level citations replace unspecified historical theorem and page comparisons. See audits/integration-batch2/ch20-review.md through ch22-review.md for the separate proof reconciliation and limitations.

## Appendices G–H — Batch 5

| Item | Verified in-book inputs and proof status |
| --- | --- |
| G.1–G.5 | Forty registry entries map to the exact sections of Chapters 1–30. The definitions and hypotheses reside in those sections. The per-entry targets and source hashes are recorded in audits/integration-batch5/appG-registry.json. |
| Definition H.1 and Proposition H.2 | The recurrence in assets/scientific.js is the reference implementation. Exact replay, strict endpoints and binary64 representability follow from the unsigned residue and dyadic midpoint calculation proved in the appendix. The ideal normal marginal follows from the displayed polar change of variables and the Gaussian normalization in Chapter 3. |
| H.2 | Chapter 16 §16.1 supplies the fine-to-coarse increment coupling. The displayed autonomous scalar Euler loop specifies a reference draw order. The finite stopping recursion refers to Theorem 30.1. |
| Proposition H.3 | Appendix E Theorem E.2 and Proposition E.5 give the independent-sample variance and bias identities. The original derivation in Appendix H combines them. The numerical-error extension uses the triangle inequality in Appendix B Theorem B.3. |
| H.4–H.5 | The deterministic replay in assets/appendix-h.js supplies the figure. The routed browser test compares it against independent integer arithmetic for all supported settings. |

No external edition or page locator is used as a proof premise for these entries.

## Chapters 1–10 — Global Batch A

The archived statement-level reviews were matched to the pre-edit manuscripts and the updated proofs were checked against the same in-book dependencies. Chapter 8 now establishes separability of each finite-horizon path space by polygonal interpolation with rational heights, using uniform continuity on compact intervals. Chapter 10 constructs its multidimensional process from Theorem 8.4 and the finite iteration of Theorem 2.12. The real-valued and completed-space conventions in Chapters 1–2 continue to apply to the updated statements.

The pinned mathlib source probes, declarations and SHA-256 hashes are in audits/global-review/batch-a/source-probes.json. For the Chapter 3 multivariate Gaussian correspondence, the pinned file has the construction at line 165 and the covariance theorem at line 196. For Chapter 5 Radon–Nikodym, the density identity is withDensity_rnDeriv_eq at line 58 of the pinned file. The proof in the manuscript uses Appendix B. The two Tao PDF probes returned HTTP 403. The complete probe log is in audits/global-review/batch-a/tao-source.log. The final locator record linked above supersedes the older exact mapping status.

## Global Batch E — final source readback

The [bibliography reconciliation](audits/global-review/batch-e/BIBLIOGRAPHY.md) records the primary and publisher sources reopened in this batch. It confirms selected Tao preliminary theorem identifiers, Hunter's divergence theorem used by Chapter 20, and the contextual book metadata and Springer chapter range. The Mörters–Peres §7.4 comparison was narrowed to its killed Brownian representation in Theorem 7.44. The later acceptance pass verified the Evans v1.2 sections. The [final G2 register](audits/global-review/final-g2/DISPOSITIONS.md) records the disposition of the remaining historical comparisons. The book's proofs and verified internal dependencies support the integrated arguments.
