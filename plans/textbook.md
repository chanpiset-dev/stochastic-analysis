# Textbook-wide mathematical development plan
Infrastructure only; execution requires explicit launch. Existing Part I detailed plans remain binding. All references below are candidates until exact editions and results inspected. Each unit must supply formal definitions, numbered results, complete proofs or explicitly established prerequisites, examples/counterexamples, notation, source ledger, figure captions and exact tests. For application chapters state model assumptions, meaningful domains, boundary conditions and limitations. No real-world trading guidance.

## A — Real analysis
Prerequisites: none.
Mathematical scope and proof obligations: Sequences, limsup/liminf, compactness, metric completeness, uniform convergence; prove completeness of real sequences and compactness criteria.
Visualization: Cauchy sequence and uniform versus pointwise convergence.
Numerical or structural benchmark: geometric tail bound.

## B — Functional analysis
Prerequisites: 2, A.
Mathematical scope and proof obligations: Lp completeness via summable subsequences; Hölder and Minkowski; Hilbert projection and Riesz representation; no RN circularity.
Visualization: Projection onto a line and Lp norms.
Numerical or structural benchmark: orthogonality and Pythagoras.

## C — ODE
Prerequisites: A.
Mathematical scope and proof obligations: Banach contraction, integral equations, Picard iteration, Gronwall and continuation hypotheses.
Visualization: Picard iterates.
Numerical or structural benchmark: exponential solution.

## D — PDE
Prerequisites: A, 2.
Mathematical scope and proof obligations: Heat and elliptic classical solutions, Fourier transform on appropriate functions, maximum principles with boundary and regularity assumptions.
Visualization: Heat modes.
Numerical or structural benchmark: sinusoidal decay rate.

## E — Numerical analysis
Prerequisites: 3, 4.
Mathematical scope and proof obligations: Monte Carlo consistency, sampling uncertainty, bias variance, discretization and reproducible random seeds.
Visualization: Monte Carlo estimator.
Numerical or structural benchmark: variance sigma squared over n.

## 1 — Measure theory
Prerequisites: A.
Mathematical scope and proof obligations: Audit existing chapter and outstanding source correspondence; extension, completion, measurable maps and monotone simple approximation.
Visualization: Preserve approved figures.
Numerical or structural benchmark: dyadic error bound.

## 2 — Lebesgue integration
Prerequisites: 1.
Mathematical scope and proof obligations: Preserve detailed plans/chapter02.md: simple integral, MCT, Fatou, DCT, product measures, Tonelli, Fubini, pushforward.
Visualization: Seven approved figures.
Numerical or structural benchmark: 1/3 integral, spike mass 1.

## 3 — Probability spaces
Prerequisites: 2.
Mathematical scope and proof obligations: Laws, CDF construction, moments, independence pi-lambda, Gaussian vectors including degenerate covariance.
Visualization: Joint and marginal distributions.
Numerical or structural benchmark: covariance transform.

## 4 — Convergence
Prerequisites: 3.
Mathematical scope and proof obligations: AS, probability, Lp, weak convergence, BC, UI, LLN and CLT; prove characteristic function prerequisites or supply established lemma.
Visualization: Coupled sequences and limits.
Numerical or structural benchmark: variance of mean.

## 5 — Conditional expectation
Prerequisites: 3, 4, B.
Mathematical scope and proof obligations: RN finite via Hilbert projection then exhaustion; conditional expectation, tower, pull-out, Jensen, conditional independence.
Visualization: Partition averaging.
Numerical or structural benchmark: tower identity.

## 6 — Processes and martingales
Prerequisites: 4, 5.
Mathematical scope and proof obligations: FDD, filtrations, stopping times, bounded optional sampling, Doob, upcrossing and UI convergence; continuous time assumptions explicit.
Visualization: Stopped random walk.
Numerical or structural benchmark: expected stopped value.

## 7 — Random walks
Prerequisites: 6.
Mathematical scope and proof obligations: Discrete walks, scaling, finite dimensional CLT, tightness criteria; defer complete functional convergence until Brownian construction is established.
Visualization: Walk scaling.
Numerical or structural benchmark: variance t.

## 8 — Brownian construction
Prerequisites: 7, A.
Mathematical scope and proof obligations: Consistent Gaussian FDD, extension theorem with precise hypotheses, Kolmogorov continuity, Wiener measure, bridge; complete Donsker proof via tightness and FDD.
Visualization: Dyadic Gaussian construction.
Numerical or structural benchmark: min(s,t) covariance.

## 9 — Path regularity
Prerequisites: 8.
Mathematical scope and proof obligations: Scaling, Hölder below 1/2, nondifferentiability, quadratic variation with partition and convergence modes, infinite variation; fractal claims only with proof.
Visualization: Variation by mesh.
Numerical or structural benchmark: expected QV t.

## 10 — Markov properties
Prerequisites: 8, 9.
Mathematical scope and proof obligations: Markov and strong Markov with filtration conditions, stopping-time approximation, reflection, hitting-time laws, recurrence dimension distinctions.
Visualization: First passage.
Numerical or structural benchmark: reflection CDF.

## 11 — Brownian martingales
Prerequisites: 6, 10.
Mathematical scope and proof obligations: Polynomial/exponential martingales, stopping and integrability; occupation and local time via justified approximation, defer Tanaka proof to 13.
Visualization: Occupation density.
Numerical or structural benchmark: expected occupation integral.

## 12 — Stochastic integration
Prerequisites: B, 11.
Mathematical scope and proof obligations: Predictability, elementary adapted integrands, density, Ito isometry, continuous modification, localization.
Visualization: Step-integrand integrals.
Numerical or structural benchmark: isometry.

## 13 — Ito formula
Prerequisites: 12, 9.
Mathematical scope and proof obligations: Taylor remainder control, covariation, multidimensional formula, product, exponential, Tanaka via smoothing/local time.
Visualization: Ito correction.
Numerical or structural benchmark: B squared minus t.

## 14 — SDE theory
Prerequisites: 13, C.
Mathematical scope and proof obligations: Strong/weak definitions, Lipschitz growth, Picard estimates, uniqueness, Gronwall, localization and explosion.
Visualization: Coupled solutions.
Numerical or structural benchmark: moment bound.

## 15 — Classical SDEs
Prerequisites: 14.
Mathematical scope and proof obligations: Drift Brownian, GBM as abstract diffusion, OU, bridge, linear SDE, invariant Gaussian; verify exact solutions.
Visualization: OU paths and laws.
Numerical or structural benchmark: OU mean and variance.

## 16 — Numerical SDEs
Prerequisites: 15, E.
Mathematical scope and proof obligations: Euler–Maruyama, Milstein scalar, strong/weak rates with assumptions, coupled increments, stability and positivity limitations.
Visualization: Log-log convergence.
Numerical or structural benchmark: exact OU or diffusion benchmark.

## 17 — Measure changes
Prerequisites: 13, 14.
Mathematical scope and proof obligations: Cameron–Martin, exponential martingale, Novikov sufficient condition, Girsanov with precise measure/filtration, Ito–Stratonovich.
Visualization: Drift change under measures.
Numerical or structural benchmark: normalized likelihood expectation.

## 18 — Markov semigroups
Prerequisites: 14, 10, B.
Mathematical scope and proof obligations: Transition kernels, semigroup, generator domain, Dynkin formula, Feller conditions; distinguish strong continuity spaces.
Visualization: Semigroup evolution.
Numerical or structural benchmark: Gaussian convolution.

## 19 — Heat equation
Prerequisites: 18, D.
Mathematical scope and proof obligations: Audit existing benchmark; heat kernel normalization, semigroup, classical regularity, initial convergence and uniqueness class.
Visualization: Preserve approved figures.
Numerical or structural benchmark: kernel mass and variance.

## 20 — Kolmogorov equations
Prerequisites: 19.
Mathematical scope and proof obligations: Backward and forward equations, adjoint, weak distributional formulation, densities only under stated hypotheses, conservation and boundary flux.
Visualization: Density transport.
Numerical or structural benchmark: OU exact density.

## 21 — Elliptic boundary problems
Prerequisites: 20, 10.
Mathematical scope and proof obligations: Harmonic functions, Dirichlet/Poisson, stopped diffusions, harmonic measure, killed/reflected distinction, Green occupation under hypotheses.
Visualization: Exit distributions.
Numerical or structural benchmark: interval harmonic linear solution.

## 22 — Feynman–Kac
Prerequisites: 21, 13.
Mathematical scope and proof obligations: Potential and source terms, initial/terminal conventions, integrability, verification with stopped Ito and uniqueness class.
Visualization: Weighted paths.
Numerical or structural benchmark: constant potential exponential.

## 23 — Statistical physics
Prerequisites: 20, 16.
Mathematical scope and proof obligations: Langevin model, fluctuation dissipation, equilibrium Gibbs under confining assumptions, overdamped limit only with established estimates.
Visualization: Equilibrium distributions.
Numerical or structural benchmark: OU stationary variance.

## 24 — Random transitions
Prerequisites: 23, 21.
Mathematical scope and proof obligations: Double well, exit times, backward ODE, invariant densities, asymptotic metastability with stated assumptions.
Visualization: Diffusion in potential.
Numerical or structural benchmark: exact one-dimensional exit integral.

## 25 — Population biology
Prerequisites: 14, 20.
Mathematical scope and proof obligations: Nonnegative population diffusions, extinction boundaries, logistic models, branching, verify existence and boundary behavior.
Visualization: Population paths.
Numerical or structural benchmark: branching moment.

## 26 — Biological transport
Prerequisites: 25, 22.
Mathematical scope and proof obligations: Diffusion advection reaction, stochastic transport, conservation, boundary conditions, model limitations.
Visualization: Transport density.
Numerical or structural benchmark: mass balance.

## 27 — Market models (abstract theory)
Prerequisites: 15, 17.
Mathematical scope and proof obligations: Mathematical models on filtered probability spaces, discounted processes and abstract no-arbitrage definitions; purely theoretical, no trading guidance.
Visualization: Abstract model distributions.
Numerical or structural benchmark: discounting identity.

## 28 — Arbitrage and replication (theory)
Prerequisites: 27.
Mathematical scope and proof obligations: Finite-state linear pricing, equivalent martingale measure under finite-dimensional hypotheses, completeness, abstract replication theorem proof.
Visualization: Finite-state linear algebra.
Numerical or structural benchmark: linear system residual.

## 29 — Black–Scholes theory
Prerequisites: 28, 22.
Mathematical scope and proof obligations: Derive abstract PDE and expectation identity under model hypotheses, boundary/terminal conditions, uniqueness class; no real trading examples.
Visualization: PDE solution comparison.
Numerical or structural benchmark: PDE residual.

## 30 — Advanced pricing and limitations
Prerequisites: 29, 16.
Mathematical scope and proof obligations: Abstract stopping problems, incomplete models, stochastic volatility assumptions and model risk; distinguish solvable cases from open extensions.
Visualization: Theoretical stopping envelope.
Numerical or structural benchmark: finite-state recursion.

## F — Advanced Brownian motion
Prerequisites: 11, 13.
Mathematical scope and proof obligations: Local time normalization, occupation, Tanaka, arcsine laws; prove supporting results without circular references.
Visualization: Occupation time.
Numerical or structural benchmark: arcsine CDF.

## G — Notation
Prerequisites: 30, 26, F.
Mathematical scope and proof obligations: Global symbol registry with local exceptions, all recurring notation linked to defining statements; audit collisions.
Visualization: None unless useful.
Numerical or structural benchmark: all links resolve.

## H — Algorithms and reproducibility
Prerequisites: 30, 26, E.
Mathematical scope and proof obligations: Pseudocode, seeded RNG contracts, test tolerances, numerical error, reproducibility manifest.
Visualization: Seed replay.
Numerical or structural benchmark: deterministic replay.

## Candidate source families
Foundations: Tao, Folland, Durrett, Billingsley, Kallenberg. Brownian motion: Mörters–Peres, Revuz–Yor. Calculus: Evans, Privault, Karatzas–Shreve, Øksendal. PDE: Evans, Friedman, Ethier–Kurtz. Numerics: Kloeden–Platen. Applications: Gardiner, Risken, Allen. Mathematical finance theory: Shreve, Peskir–Shiryaev. Verify access, editions, theorem numbers and hypotheses; do not reproduce copyrighted text.
