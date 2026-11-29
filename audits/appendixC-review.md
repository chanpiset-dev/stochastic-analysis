# Appendix C independent mathematical review

Baseline `25a8278`. Independent reviewer examined the hypotheses, proofs, endpoint cases, sources and dependencies.

| Result | Finding | Disposition |
|---|---|---|
| C.1–C.2 | Contraction estimate, iteration bound, uniqueness and constant-map case verified. | Retained. |
| C.3 | Low. A singleton interval satisfies the integral equation but has no one-sided derivative. | Restricted the equivalence to nondegenerate intervals. |
| C.4 | Completeness, displacement, both time directions, equality at the ball boundary and zero Lipschitz constant checked. | Retained. |
| C.5 | Low. Prove accuracy and uniqueness of the exponential solution directly before using maximal-interval theory. | Added the integrating-factor uniqueness proof. |
| C.6–C.7 | Low. Treat a degenerate time interval directly and specify where each field must be defined. The argument covers zero initial bound. | Added the endpoint case and stated the needed field evaluations. |
| C.8 | Low. The proof establishes failure of compact containment on every tail. It does not require eventual escape. | Stated the quantified tail result, cited coordinate completeness and added a bounded example approaching the domain boundary. |
| C.9 | Smoothness on compact rectangles and divergence at the right endpoint verified. | Retained. |

Source correspondence is recorded in SOURCE_LEDGER.md.

## Technical validation

The full textbook development gate passed locally on `062e120` with Python 3.12, Node 22 and system Chromium. The Picard browser checks exercised the initial iterate, exact endpoints for indices one and two, the tenth-iterate remainder bound, and keyboard input at 1280, 768, 390 and 320 pixels. The generic suite rendered all expanded formulas and checked page errors, overflow, duplicate IDs, input labels and local anchors at all four sizes. See appendixC-browser-results.json and the desktop and mobile figure captures.
