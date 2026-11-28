# Source ledger

Chapter 1 references the author-provided preliminary edition of Terence Tao, *An Introduction to Measure Theory*, AMS GSM 126 (2011): https://terrytao.wordpress.com/wp-content/uploads/2012/12/gsm-126-tao5-measure-book.pdf . Printed section start pages checked against the contents. Exact result-number correspondence is not claimed without direct inspection.

| Chapter 1 results | Source section / printed start page | Classification | Verification |
|---|---|---|---|
| 1.1–1.5, 1.14–1.16 | §1.4, p.79 | Standard abstract measure theory; independently proved | Section location verified; individual result mapping pending |
| 1.6–1.9 | §1.7, p.179 | Outer measure and extension; independently proved | Section location verified; ring formulation is our own |
| 1.10–1.13, 1.19 | §1.2, p.17; §1.4, p.79; §1.7, p.179 | Euclidean measure and completion; independently proved | Section locations verified |
| 1.17 | §1.3, p.46; §1.4, p.79 | Simple approximation; independently proved on abstract spaces | Section locations verified |
| 1.18 | §2.3, p.232 | Probability context; independently proved pushforward | Section location verified; exact correspondence pending |

Earlier chapters: retain separate source audits in audits/. No source text reproduced.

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
