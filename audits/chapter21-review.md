# Chapter 21 — two separate adversarial mathematical review passes (offline)

**Status:** Provisional, not an independent external referee report. **Reviewer:** ChatGPT; two separately recorded same-model passes. **Source:** `src/chapters/21.html`; frozen baseline archive `4d8143660d3f307ea34c8c6f42cd1c2520cb5918`. All work is offline. No official ledger changes.

## Pass A — statement-by-statement challenge

| Result | Adversarial question | Finding and disposition |
|---|---|---|
| Definition 21.1 | Is `X_tau` even defined if `tau=inf`? | Theorem 21.2 proves almost-sure finite exit before any use of the endpoint law. Endpoint starts explicitly have time zero. |
| Theorem 21.2 | Is optional stopping justified for `X^2-2Dt` at a random time? | Stop by `tau ∧ t`; bounded stopped stochastic integrand gives an integrable Itô martingale, and the path remains in `[a,b]`. Uniform bound on `E[tau∧t]` followed by monotone convergence is sufficient. |
| Theorem 21.3 | Can stopped Brownian motion overshoot an endpoint? | No: continuity. Boundedness of `X_{tau∧t}` and finite exit justify bounded convergence. Algebraic exit weights sum to one. Verify both endpoints and `D→0+` as a limit (the latter is not within the theorem). |
| Example 21.4 | Does exit side actually depend on the diffusion rate? | No, scaling time changes duration but not the linear hitting probability, as (21.1) shows. |
| Theorem 21.5 | Is the Green normalization off by a factor of two? | Tested the jump `∂_x G(x,y)|_{y+}-∂_x G(x,y)|_{y-}=-1/D`, so `-D∂_{xx}G=δ_y`; direct integration gives `E tau=x(1-x)/(2D)` on the unit interval. |
| Theorem 21.5 | Are derivatives and endpoint limits legitimate for merely continuous `f`? | Split integral at `x`; the first derivative is continuous and second derivative equals `-f/D` in the interior. Bounded `u'` on `[a,b]` permits stopped Itô; boundedness of `f` and finite expected time give dominated convergence. |
| Theorem 21.5 | Does equality for continuous tests establish the Borel occupation identity? | Both sides are finite measures. Uniqueness from equality on continuous functions is valid on compact metric `[a,b]`; distinguish uniqueness of measures from pointwise Green densities. |
| Theorem 21.6 | Does boundary verification secretly assert existence or bounded exit time automatically? | It explicitly assumes finite mean exit and pre-existing `C²` solution. Compact exhaustion, path continuity and dominated convergence suffice. It neither proves solution existence nor regularity of boundary points. |
| Definition 21.7 | Are killed and reflected processes confused? | No: `P_t^Ω1=P(τ>t)`. Reflection is described as an unconstructed different boundary model. |
| Figure 21.1 | Are probability and time scales falsely conflated? | Separate vertically stacked panels and fixed scales; tested all endpoints, `D` grid, native keyboard. |

## Pass B — independent-in-time skeptical recheck (same model)

1. Re-derived `D∂²u=-f` directly from the split Green representation; verified that a constant `f=1` gives the quadratic positive expected exit time, ruling out sign inversion.
2. Re-derived two-point harmonic measure from the bounded stopped martingale; `x=a,b` and `g(a)=g(b)` cases produce correct traces.
3. Rechecked the compact exhaustion argument: for each sample path and each pre-exit finite segment, its compact range is strictly inside the open domain, so it eventually lies in one exhaustion compact. Finite mean exit permits a single integrable dominating function for the source.
4. Numerically checked midpoint Green occupation quadrature against the exact parabola for 28 parameter cases (four diffusivities × seven start points), absolute error `1e-9` under the implemented grid.
5. Checked that Theorem 21.6 requires global continuity of the diffusion and the original Chapter 20 generator; no stochastic reflected-boundary construction is imported.

**Substantive corrections during drafting:** made the finite-exit proof precede endpoint expectations; separated `C²` uniqueness from existence; required finite mean exit in the domain-level theorem; specified the difference between absorption and reflection; fixed the numerical benchmark normalization `2D` explicitly. No uncorrected demonstrated false statement identified in these passes. This is a mathematical audit record, not independent human certification.

**Open:** externally verified printed textbook result/page locators; full MathJax-all-proofs audit; hosted/physical browser; formal Chapter 20 prerequisite validation; complete development-gate pass.
