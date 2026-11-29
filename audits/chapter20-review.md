# Second separate-pass review
Baseline 4d8143660d3f307ea34c8c6f42cd1c2520cb5918. Reviewer: ChatGPT, same-model separate pass, not independent expert. Original SHA256 85df14b5628514939cc9466db48e149738c040a5ab08a5984de4017717b0b868; corrected SHA256 55805cf1d60dfca94200e7ff79d40e7151b41851dbba62620542460fbd1a775a.

| Statement | Challenge and disposition |
|---|---|
| 20.1 | Kernel measurability and probability normalization: Chapter 18 kernels supplies measurable probability kernel. Retained. |
| 20.2 | Countable additivity, signed bounded tests, semigroup order, narrow continuity without moments: valid by bounded/monotone convergence. |
| 20.3 | Left derivative and domain invariance: valid; uniqueness uses scalar evaluation and endpoint continuity. Added overlap attribution and zero-generator counterexample to spatial regularity. |
| 20.4 | Stopped stochastic integral bounded on compact cylinder, no derivative bounds globally required; terminal and initial limits use bounded convergence. Retained. |
| 20.5 | P1 missing explicit joint measurability for Fubini: added argument via synchronous estimate and path continuity; time-dependent test integrands jointly continuous and uniformly bounded on finite time. No moment restriction. |
| 20.6 | Singular law counterexample valid; added narrow initial trace distinction. |
| 20.7 | Local finiteness and compact test support suffice for distribution (order at most two on each compact). Retained. |
| 20.8 | Joint continuity of listed derivatives suffices for integration by parts and pointwise equality; no density existence asserted. Retained. |
| 20.9 | Bounded C1 domain and jointly continuous derivatives suffice for classical divergence theorem; external locator remains open. No claim of reflected-process construction. |
| 20.10 | Gaussian moments, sign of drift, normalization and invariant law checked algebraically; no inference from formal stationary PDE alone. Retained. |
| 20.11 | P1 incorrect source attribution: Chapter 3 does not prove characteristic function. Added self-contained real-variable derivation using differentiation and integration by parts; zero variance included. |

Recheck: new Gaussian identity follows from C'=-kC and odd sine integral; joint continuity follows by splitting varying initial point and time and applying (18.1) on a common finite interval. No new numbered results or anchors. No unresolved demonstrated false theorem; external divergence theorem locator and generated crossrefs remain pending. No browser/CI/implementation or independent review performed.
