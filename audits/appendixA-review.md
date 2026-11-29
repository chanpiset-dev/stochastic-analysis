# Appendix A independent mathematical review

Manuscript baseline: `0f8beec`. The independent reviewer inspected the numbered results and their proofs, boundary cases, and the mathematical plan.

| Result | Finding | Disposition |
|---|---|---|
| A.1–A.3 | Low. The metric domain and real completeness axiom should appear before they are used. Extended-real tail infima and suprema are well-defined. | Specified the distance domain and stated the least-upper-bound property before the tail analysis. |
| A.4 | Low. The increasing-index selection can be more explicit. The proof works for bounded sequences with finite tails. | Specified the maximum used to choose the next tail and justified it by monotonicity. |
| A.5 | No defect found. The bounded-tail step and subsequence argument establish Cauchy completeness from the order axiom. | Retained. |
| A.6 | No defect found. The formula includes the empty sum, and the strict threshold gives index seven. | Retained. |
| A.7–A.9 | Low. State the Euclidean metric explicitly. All implications, including the relative open cover and empty set cases, were checked. | Added the Euclidean distance formula. |
| A.10–A.11 | Low. Identify the metric used in the continuity conclusion. The boundedness argument precedes use of the uniform norm on the limit. | Specified the metric in the continuity hypothesis. |
| A.12 | No defect found. The endpoint limit and the uniform bound on each smaller interval are valid. | Retained. |

Source correspondence is recorded in SOURCE_LEDGER.md. This review is independent critical review, with no claim of formal certification.

## Technical validation

The full textbook development gate passed locally on implementation commit `f928971` with Python 3.12, Node 22 and system Chromium. It includes the 31 numerical regressions, Chapter 19 generated tests, Chapter 1 controls, Appendix A exact numerical and keyboard checks, the generic expanded-math suite and the synthetic appendix fixture.

Appendix A's generic checks passed at 1280, 768, 390 and 320 pixels with no page errors, math errors, broken local links, repeated IDs, unnamed inputs, author attribution in the chapter, or page overflow. See appendixA-browser-results.json. Rendered power-figure evidence is stored at 1280 and 390 pixels. Hosted and physical-device checks remain part of integration.
