# Part I integrated preview

Textbook source revision: `a81558a142a97f47c2c60a9ec3f84e14ca190e0f`.

## Coverage and dependencies

- Manifest covers Chapters 1–6, retains the Chapter 19 benchmark, and includes Appendices A–E. Thirteen pages were generated including the title page.
- All 37 generated cross-page links in main content resolved to an existing page and, where applicable, an existing fragment. The generic suite separately exercises local anchors, labels, expanded mathematics and responsive widths.
- Chapter 2 uses Chapter 1 measure continuity, measurable approximation and the pi–lambda lemma. Chapter 3 uses Chapter 2 integration and product laws. Chapter 4 uses Chapter 3 moments, independence and Gaussian laws. Chapter 5 uses Appendix B's real Hilbert representation and Chapter 2 integration. Chapter 6 uses Chapter 5 conditional expectations and Chapter 4 uniform integrability. The independent statement-level reviews and exact source scope are recorded in the chapter audits and source ledger.
- The book title page supplies author attribution. The generated chapter and appendix browser checks include title and main-content author assertions.

## Validation

The full local textbook development gate exited successfully on the source used for this preview candidate. Source, assets, test code and gate scripts matched the tested snapshot. GitHub PR build artifact run 46213224951 succeeded. The source validation run is 46213224973. Hosted Pages validation follows the deployment workflow.

The GitHub development gate succeeded on revision `a81558a` in [run 46213224973](https://github.com/chanpiset-dev/stochastic-analysis/actions/runs/46213224973). The designated preview-only repository received deployment commit `2b19e53dc1aacba8ee0de362271c9395f7bffc40`, which pins that exact source and records it in the generated site. [Pages deployment run 46213467211](https://github.com/chanpiset-dev/stochastic-analysis-preview/actions/runs/46213467211) is pending verification.

## Deployment verification

Pages run 46213467211 succeeded. The public job record shows success for source checkout, the revision artifact step, Chapter 1 smoke checks and the Pages deployment step. The deployment workflow commit pins textbook source `a81558a142a97f47c2c60a9ec3f84e14ca190e0f` on push. The hosted endpoint returned proxy HTTP 403 from this cloud environment, so this verifies the workflow and source pin, with direct hosted-browser and physical-device checks still unavailable.
