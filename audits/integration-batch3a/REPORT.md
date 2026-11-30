# Integration Batch 3A checkpoint

The checked-out and remote starting revision was 8f629ce2ba905e6da57703f4f203f3ee8bddf21b. The official ledger listed 39 unfinished integration prerequisites and selected ch23-manuscript. Chapter 23's infrastructure, ch20-validate and ch16-validate prerequisites were complete. The Chapter 23 checkpoint was saved before Chapter 24 work. Chapter 24's infrastructure and ch21-validate prerequisites were complete. Its ch23-validate dependency was satisfied provisionally by the Chapter 23 evidence in this batch.

| Official task criterion | Chapter 23 | Chapter 24 |
| --- | --- | --- |
| Write complete original manuscript (G1) | Preserved the recovered results. Clarified the conditional start of the stationary coupling using an independent Gibbs initial draw. | Justified the global drift extension, uniqueness through the first exit, boundary starts and the mean-zero stopped integral. Clarified that the logarithmic result counts exits through both endpoints. |
| Statement-level adversarial review and source verification (G2) | ch23-review.md reconciles 23.1–23.4 with the inherited independent review and checks the added conditioning step. | ch24-review.md reconciles 24.1–24.2 and the flat benchmark with the inherited independent review. |
| Implement or preserve approved content and figures (G3) | Clarified thermal energy notation and linked each control to its visible output. | Clarified the meaning of the exact benchmark, linked slider outputs and moved the horizontal axis label inside the SVG. |
| Execute unit tests and checkpoint (G4) | The unchanged unit passed. The routed test checked 168 slider combinations per width, independently comparing the Gaussian readouts and both plotted curves. | The unchanged unit passed. The routed test checked 8 flat-well settings and all 19 double-well settings per width, including the geometry and an independent adaptive quadrature reference. Maximum relative error in the exit-time readout was about 0.00194%. |

The routed tests passed at 1280, 768, 390 and 320 px. These checks covered keyboard endpoints, associated numeric outputs, default restoration on reload, expanded MathJax and viewport containment. Both chapters use deterministic figures with manual sliders. SVGs have image labels, and the figure readouts are live status text. Static checks resolved 19 internal links and all 10 numbered equation anchors without duplicate IDs. Chapter 24's first supplemental run hit a Playwright slider formatting error. Its corrected run passed and the initial log is retained.

The exact proof inputs are the internal sources identified in the chapter reviews. The essential premise mappings and independent review were reused where their hashes matched. The results on invariance, coupling, exit and logarithmic scaling are derived in the manuscripts. Exact external edition and page correspondence remains open where unavailable, and no such locator is used as a proof premise.

The previous full development run remains historical. This checkpoint uses fresh targeted evidence and preserves the unchanged quality gates. Hosted CI, Part V preview, physical-device checks and publication approval remain separate. Part IV and production were left unchanged.

The eight-entry proposal is unapplied. If independently accepted and applied in order, 31 integration prerequisites would remain and the scheduler would prioritize ch25-manuscript. The next action is independent review of this checkpoint against ledger-proposal.json. No Chapter 25 or 26 work was started.
