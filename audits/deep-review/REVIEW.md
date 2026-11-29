# Separate adversarial review — Chapters 20–22
Baseline: previous offline batch, originating at 4d8143660d3f307ea34c8c6f42cd1c2520cb5918. Same-model review, not independent human certification. No remote writes.

## Statement-level findings
- 20.1–20.2: kernel extension, semigroup composition and narrow continuity valid by bounded convergence. Explicit positive dimensions added.
- 20.3: domain invariance and norm uniqueness argument sound under bounded coefficients; no assertion of spatial smoothing.
- 20.4: compact localization and endpoint limits sound; added elapsed-time uniqueness via time reversal.
- 20.5–20.6: compact support bounds integrands even with unbounded coefficients; no density or weak uniqueness inferred.
- 20.7–20.9: distributional signs and flux balance consistent; current requires separate product regularity. Exact divergence theorem source locator remains open.
- 20.10–20.11: Gaussian moments, stationary law and detector identity consistent with Chapter 15 and direct differentiation.
- 21.1–21.4: stopped second moment and affine harmonic measure valid; bounded stopped path controls convergence.
- 21.5: Green kernel sign and derivative jump correct. Explicit C2 extension by endpoint Taylor polynomials closes Itô domain gap.
- 21.6: pointwise finite mean exit only yields pointwise verification; global uniqueness needs all starting points. Corrected quantifier, exhaustion starts inside compact interior, added zero-diffusion counterexample.
- 21.7: zero extension of killed payoff makes expectation defined on exited paths.
- 22.1–22.2: finite horizon bounds justify localization and uniqueness, not classical existence.
- 22.3: removed unsupported core designation; proved future path weight conditioning by deterministic Riemann products and Chapter 18.1. Generator inclusion follows from norm limit; full domain characterization remains outside scope.
- 22.4: explicit interior starting point, exhaustion and dominated limit at s=0.
- 22.5–22.6: Fourier and constant-source formulas consistent with signs and zero-potential limit.
- 22.7: supplied positive small-ball probability proof using stopped Brownian second moment and deterministic interval iteration. Gaussian tail lower bound and divergent sum valid.

## Pedagogy and scope
Added concrete failure of uniqueness without exit hypothesis, clarified time clocks and generator domain versus core. Preserved all statement IDs, numbered equations, figure controls and chapter scope. No general elliptic or parabolic classical existence theorem added; that is a deliberate scope limit, not a proved result. External theorem/page mappings and independent human review remain open.

## Rendering regression
Expanded-proof audit initially failed at 768px (scroll width 810). Scoped inline MathJax containment to three chapter markers. Final expanded-proof test passes 12 chapter/viewport combinations, 181/148/192 expressions per chapter, zero MathJax or JS errors, no page overflow. Existing figure tests and structure gate rerun. Full routed gate not rerun in this revision; prior loopback blocker remains unresolved. No gate weakened.
