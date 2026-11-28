# Chapter 2 — Lebesgue integration: proposed manuscript plan
Status: implementation authorized as part of approved Part I batch; mathematical and technical gates remain mandatory.

Prerequisites: Chapter 1 measures, continuity, measurable maps, simple approximation, extension and pi-lambda lemma.
1. Nonnegative simple integrals: canonical representation, common refinement, independence, monotonicity, additivity; convention 0 times infinity = 0.
2. Nonnegative measurable integral: supremum over simple minorants; indicator identity and monotonicity.
3. Monotone convergence: for simple minorant s and 0<c<1 use increasing sets {f_n >= cs} and continuity of measure; then supremum and c up to 1. Derive additivity by paired simple approximants.
4. Fatou lemma via tail infima; strict examples.
5. Signed integral: positive/negative parts, undefined infinity minus infinity, L1 and triangle inequality; null sets and a.e. equality.
6. Dominated convergence via Fatou applied to g +/- f_n; integrable domination, a.e. limits; moving spike counterexample.
7. Riemann versus Lebesgue: bounded Riemann integrable functions on compact intervals; step bounds squeeze; Dirichlet indicator counterexample.
8. Product sigma-algebra and product measure: rectangles, sections, sigma-finite existence via section integrals and pi-lambda, uniqueness via finite exhaustions.
9. Tonelli: section measurability and rectangle indicator identity, pi-lambda on finite restrictions, simple approximation and MCT; sigma-finite spaces.
10. Fubini: absolute integrability and almost everywhere integrable sections; signed counterexample without absolute integrability.
11. Pushforward integration: indicator, simple, nonnegative and integrable signed cases; bridge to expectation in Chapter 3.
12. Notation, dependency summary and references.

Proposed figures: CH02-F01 weighted simple integral; F02 horizontal level partition versus Riemann domain partition; F03 monotone approximation and exact integral convergence; F04 moving spikes showing Fatou and failed DCT; F05 signed positive/negative area; F06 dominated sequence with fixed integrable envelope; F07 product sections and iterated integrals. Each has mathematical caption, direct labels and exact benchmark. Static comparisons for categorical cases; sliders only for ordered parameters. Preserve half-open step endpoints and distinguish function graphs from integration areas.
References: Tao preliminary edition sections 1.3, 1.4, 1.7 (printed starts 46,79,179); exact statement mapping before implementation. All proofs independently written. No manuscript or website implementation in this planning commit.
