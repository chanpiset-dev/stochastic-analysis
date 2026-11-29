# Chapter 22 — two separate adversarial mathematical review passes (offline)

**Status:** Provisional, not independent expert review. **Reviewer:** ChatGPT, separate same-model passes. **Source:** `src/chapters/22.html`; recovered baseline. Official task ledger unchanged.

## Pass A — proof and hypothesis examination

| Result | Adversarial question | Finding and disposition |
|---|---|---|
| Definition 22.1 | Can the exponential be nonintegrable even with negative potential? | Bounded `V` gives the deterministic bound `exp(±T||V||∞)`; no sign restriction is needed. |
| Theorem 22.2 | Does a local Itô martingale become a true martingale without global derivative bounds? | Stop both time strictly before terminal `T` and space at radius `R`; coefficients and derivatives are bounded on the resulting compact cylinder, so the stopped stochastic integral has zero expectation. |
| Theorem 22.2 | Do the limits commute with the expectation? | Fixed horizon and uniform boundedness of `u,V,F` dominate the weighted terminal and source terms; `R→∞`, `ε→0` and `s↓0` are justified separately. |
| Theorem 22.2 | Are we claiming classical existence merely from an expectation? | No. Bounded classical solution is a hypothesis; verification and uniqueness only are concluded. |
| Theorem 22.3 | Is it legitimate to call a weighted operator a probability semigroup? | No such claim. Positive semigroup bounded by `exp(t||V^-||∞)`; for negative `V`, mass may grow. |
| Theorem 22.3 | Does `Q_t` preserve `C0` when `V` is continuous but not uniformly continuous? | Vanishing at infinity follows from the `P_t|f|` bound; continuity at each given `x` follows by a local compact truncation and the Chapter 18 synchronous estimate. `Q_t-P_t=O(t)` ensures norm continuity at zero. |
| Theorem 22.3 | Is the generator statement too broad? | Restricted to bounded diffusion coefficients and `f∈C_c²`; no claim that this subset is the entire generator domain. The weighted Itô identity yields `Q_tf-f=∫Q_s(Lf-Vf)ds` and norm limit. |
| Theorem 22.4 | Is an infinite expected exit time a problem? | No. The stopped time `η≤T-s`, so the source integral is deterministically bounded; bounded terminal and boundary traces justify the limit. |
| Examples 22.5–22.6 | Are sign conventions and `c=0` consistent? | With `L=D∂xx`, `Q_t cos(kx)=exp(-(c+Dk²)t)cos(kx)`. The constant source is `1/2` and the limit `c→0` is `1+h/2`. |
| Proposition 22.7 | Does large negative potential *actually* cause divergence? | Disjoint Gaussian displacement events of probability at least `c exp(-Cn²)` contribute weight at least `exp(c'n⁴)`; the lower-bound series diverges. |
| Figure 22.1 | Does numerical division by zero occur for `c=0`? | Separate exact branch for `c=0`; `expm1` for nonzero `c`; independent midpoint quadrature benchmark and four-width control checks. |

## Pass B — separate skeptical re-derivation

1. Re-differentiated the weighted product `Z u`: `dZ=-ZV ds`, so PDE `u_s+Lu-Vu+F=0` produces drift `-ZF`, precisely matching the positive source integral in the representation.
2. Rechecked the semigroup order using the Markov property and additive potential: `Q_{s+t}=Q_s Q_t`, not an unweighted expectation or an adjoint reversal.
3. Rechecked the bounded-class uniqueness step: the difference of two solutions has zero terminal/source/boundary data; its representation is zero without an independent maximum-principle invocation.
4. Verified endpoint cases `h=0`, `c=0`, `k=0`; the plotted `c∈[0,2]`, `h∈[0,4]` range does not extrapolate results to negative potential. The separate negative-potential example is analytic, not plotted.
5. Checked the counterexample lower bound on disjoint events; since the quartic exponent dominates Gaussian decay, even the terms of the lower-bound sum do not vanish.

**Substantive corrections during drafting:** distinguished verification from classical existence; restricted the generator identification to `C_c²` and bounded diffusion coefficients; treated signed potentials explicitly and gave a rigorous counterexample to careless unbounded negative potentials; included a separate zero-potential formula to avoid a removable singularity bug.

**Open:** verified print-edition/source locators outside the uploaded repository, full all-proofs MathJax gate and hosted tests, official Chapter 19/20/21 validation prerequisites, independent human review, full production integration.
