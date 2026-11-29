# Chapters 1–3 evidence reconciliation

This was a targeted same-agent readback of foundation mechanisms and edge cases. It extends the recovered Pass 2A and source-bound independent reviews in audits/academic-autonomous/ch01–ch03. Exact external edition and page mappings remain outside this pass. No new corrections emerged. The historical Pass 2A browser failure remains recorded separately from current tests.

## Chapter 1

Definitions 1.1–1.12 specify the ambient set, relative complements, sigma-algebra, extended nonnegative mass, ring versus sigma-algebra, domains of preimages, finite ranges and total mass one for probability. Empty sets and null completions use the corresponding ambient spaces. The definitions and numbered results use separate number sequences.

- **Proposition 1.1.** Test membership pointwise in the two De Morgan identities. Complements are relative to the same set. Empty families obey the ambient-set and empty-set conventions.
- **Theorem 1.2.** The power set is an available sigma-algebra. The intersection of the nonempty family of sigma-algebras containing the generators is closed under relative complements and countable unions. An empty generating family is permitted.
- **Proposition 1.3.** Rational-endpoint neighborhoods provide a countable Euclidean base, so an open set is a countable union of basis members. Each basis member is Borel. Degenerate empty open sets are covered by the empty union.
- **Proposition 1.4.** From a countably additive measure, monotonicity follows from nested difference and subadditivity from disjointification. These arguments use nonnegative addition even with infinite mass.
- **Theorem 1.5.** Increasing measurable sets decompose into disjoint increments. The decreasing identity instead requires the first member to have finite measure to pass to increasing complements within it.
- **Proposition 1.6.** Nonnegative covering costs and a zero-cost empty cover give the empty-set value. A finite infimum can be approximated to any positive tolerance. Sum countably many such cover costs with a summable error budget. An infinite bound is immediate.
- **Theorem 1.7.** Repeated finite splitting yields a lower bound for the disjoint measurable pieces. Countable subadditivity supplies the reverse bound. The criterion is stable under complements, and disjointifying gives countable unions. Sets of outer measure zero and their subsets pass the criterion, giving completeness.
- **Theorem 1.8.** Countable premeasure additivity on the ring gives the covering outer measure the correct ring values by ring differences. The ring sets satisfy the splitting criterion. Sigma-finite restrictions make finite uniqueness on a generating pi-system apply and exhaustion removes the restriction.
- **Lemma 1.9.** Minimal lambda class plus nested differences yields closure under intersections with a generator, then with arbitrary members by the same argument. Finite intersections and complements turn disjoint-union closure into sigma-algebra closure.
- **Proposition 1.10.** Common coordinate refinements give finite additivity of half-open boxes. Compact inner approximations and open enlargements reduce the countable cover lower bound to a finite subcover. The boundary layer costs tend to zero on bounded boxes.
- **Theorem 1.11.** The box premeasure extends under 1.8. Rational boxes generate Euclidean Borel sets and finite-volume cubes exhaust space, giving uniqueness for positive integer dimension.
- **Theorem 1.12.** The measurable lower and upper bounds in the characterization differ by a null set by assumption. Countable combinations of null errors stay inside measurable null sets. Extension agrees on original sets and completeness follows by taking subsets of a measurable null envelope, without subtracting infinite masses.
- **Theorem 1.13.** Translation invariance of Borel Lebesgue measure follows by transporting the box rule and uniqueness. It extends through the null-sandwich completion. Countably many disjoint rational translates of a representative set lie in a bounded interval and cover an interval, excluding both zero and positive mass for a measurable representative.
- **Proposition 1.14.** The sets with measurable preimage form a sigma-algebra. Testing all generators thus suffices, including complements and countable unions.
- **Proposition 1.15.** Borel arithmetic on finite real values and rational-threshold set expressions for extrema and limits yield measurable functions. Extended values are compatible with limits but may make subtraction undefined.
- **Proposition 1.16.** A real measurable function on the finite partition cannot take distinct values on a block because a separating threshold would split that block. A function constant on every block has all preimages as measurable unions.
- **Theorem 1.17.** Quantized dyadic lower bounds with an increasing cutoff are simple and increase pointwise to a nonnegative measurable function, including the infinite-value case. For bounded input the cutoff eventually ceases to apply and the mesh error provides uniform convergence.
- **Proposition 1.18.** Measurability makes the pullback of each target set an event. Preimages preserve disjoint unions and take the full target space to the entire domain, so countable additivity and unit mass transfer.
- **Theorem 1.19.** Compare box-cover cost with measurable supersets. On sets of finite outer measure, intersect near-optimal Borel covers to obtain a Borel hull of matching mass. Splitting and exhaustion reconcile the complete measures when infinite mass prevents finite cancellation.

## Chapter 2

Definitions 2.1, 2.3, 2.7 and 2.11 keep nonnegative integrals extended, require absolute integrability for finite signed integration, and specify the product sigma-algebra and measurable sections. The zero-coefficient and empty-set conventions avoid undefined products.

- **2.2.** Take a common measurable partition of simple functions. Subdividing a cell preserves its integral by nonnegative additivity. Zero coefficients contribute zero even for infinite cells.
- **2.4.** For each nonnegative simple minorant of the limit, a fixed strict fraction of its positive values is eventually attained by the increasing sequence. Continuity from below on its finitely many cells gives the lower bound. Taking the supremum of minorants includes infinite integral.
- **2.5.** Use increasing nonnegative simple approximations, add on a common refinement, then pass to the limit by 2.4. No signed infinite difference enters.
- **2.6.** Tail infima increase to the liminf. Their integrals bound all later integrals from below, so 2.4 gives Fatou, including an infinite limiting bound.
- **2.8.** Simple functions supported on a measurable null set integrate to zero, then nonnegative approximation extends the result. Integrable functions have measurable finite representatives after modifying on a measurable null envelope. Absolute-value domination gives the triangle inequality.
- **2.9.** Work off the union of the measurable exceptional sets. Finite domination and Fatou on both signs give the matching inequalities with finite cancellation. Arbitrary subsets of null sets need no measurability assumption in this argument.
- **2.10, lines 41–42.** This historical inventory row was blank. For bounded Riemann-integrable data, bracket by upper and lower measurable Darboux steps with gaps tending to zero. Their monotone envelopes differ only on a measurable null set. Completed Lebesgue measurability then follows by sublevel comparisons, and squeezing proves equality of integrals. The singleton interval has both integrals zero. The rational indicator illustrates failure of the converse.
- **2.12.** Start on finite products, where the rectangle generating family and the lambda-system argument establish measurable section integrals. Nonnegative additivity gives the measure, finite uniqueness applies on rectangles and sigma-finite decomposition removes the finite restriction. Zero times infinite means zero here.
- **2.13.** The section formula starts with nonnegative indicators, then simple functions, then arbitrary nonnegative measurable functions by monotone convergence. Both sides may be infinite.
- **2.14.** Tonelli gives finite absolute section integrals almost everywhere. The exceptional sets are measurable. Apply 2.13 to the positive and negative parts and subtract finite totals. The mixed counting/Lebesgue diagonal illustrates the failure outside the sigma-finite setting.
- **2.15.** The indicator pushforward identity is just the preimage definition. Simple and monotone approximation extend it to nonnegative data, then separate positive and negative parts for integrable data.

## Chapter 3

- **3.1–3.2, lines 4–5.** A measurable scalar or vector has a probability law by pushforward. Chapter 2.15 transfers nonnegative integrals and absolute-integrability tests before assigning signed expectations.
- **3.3, line 11.** The monotone right-continuous distribution function with limits zero and one admits a generalized inverse on the open unit interval. The threshold event has its stated length; at jumps the weak inequality gives the correct endpoints. Equality of CDFs determines Borel laws by half-line generators.
- **3.4–3.6, lines 18–21.** Finite second moments ensure finite mixed covariances by Cauchy–Schwarz, and the affine map identity comes from centering and matrix multiplication. Nonnegativity of a measurable variable gives the threshold expectation bound even when the mean is infinite. Apply it to the square of the centered variable for Chebyshev.
- **3.7–3.9, lines 24–26.** Independence means factorization on product preimages. Generator families containing the entire space permit testing complements and pass the rectangular factors through one lambda-system coordinate at a time. Product laws and Tonelli give absolute product integrability; signed Fubini then gives factorized expectations.
- **3.10–3.11, lines 38–39.** Gaussian normalization follows from the product integral and the one-dimensional Gaussian identity. Symmetry, integration by parts and orthogonal normal invariance give means, variances and Gaussian projections. A zero projection is a point mass.
- **3.12, line 42.** A symmetric positive semidefinite covariance has a real Gram factor by spectral decomposition. Equal Gram matrices give an isometry of the corresponding row spans, including rank-deficient spans. Pad and extend the isometry orthogonally before applying normal invariance. This proves law uniqueness without requiring an invertible covariance.
- **3.13, line 46.** Vanishing cross covariance in a jointly Gaussian vector gives a block diagonal covariance. Construct independent Gaussian blocks using independent inputs and apply 3.12 to identify the joint law. The example of a centered symmetric variable and its square illustrates why lack of covariance alone cannot imply independence outside this class.

## Current source hashes

98a2877e27a5fb864b999a05ec05a298b7f9fec1c3b944aa594f220372b5e505  src/chapters/01.html
a3b2b6399ae24095494e72b8190382dd3fed8fd3f14a4ff303dbc9d0d80470e3  src/chapters/02.html
b46ac890d8508835f854c9037223f0fb4fcb833a4c1cac4b9e09cd4f15ac49d1  src/chapters/03.html
