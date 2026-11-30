# Integration prerequisite validation, batch 1

Local branch and remote recovery/academic-audit both started at
26ffd365f8fd55650f2e1dea3b88f3783ecc2223. The Chapter 19 control readouts are an
uncommitted local delta. The official ledger records both tasks as pending and their
direct dependencies as complete. Every recorded transitive prerequisite has completion
evidence. See evidence.json for hashes, commands, results, and the dependency chains.

## Acceptance criteria and disposition

Both tasks have the official description “Execute unit tests and checkpoint.”
QUALITY_GATES.md G4 and the shared specification define the unit validation evidence.
The ledger makes hosted CI and verified preview separate downstream work in
part4-preview and part6-preview. The recommended status below applies to the chapter
unit tasks. It does not complete those previews or any publication gate.

| Criterion | Chapter 19 | Chapter 27 |
| --- | --- | --- |
| Mathematics and proof completeness | Current manuscript matches the independent record and the more detailed post-recovery proof check. Positive heat time and diffusivity, the time-zero Dirac limit, Gaussian convolution, stopped Itô verification, bounded-class uniqueness and ideal IID sampling are covered. | Current manuscript matches the independent proof review. The finite-state separation, usual filtered Brownian model, equivalent drift change and weighted square-integrability argument cover the stated gain class. |
| Numerical and figure benchmarks | Reused 31/31 numerical checks for the unchanged Gaussian/RNG benchmarks. Fresh routed checks verified plotted heat-kernel peaks, variance and point mass, the Gaussian smoothing benchmark and the zero and positive-time endpoint estimates. Seeded paths and MC are illustrations, and midpoint convolution is an approximation. | Reused the unchanged official unit run and checked all 55 control combinations at each width, including both rate extremes and time zero. Compared all four plotted curves with independently computed means and Gaussian quartiles, within the stated geometric tolerance. These are deterministic analytic curves. |
| Controls, keyboard, playback and reset | Ran Play/Pause/Reset via keyboard in all four labs. Verified timer handover, zero-time restart, path toggle and clamping, resampling, seeded replay, and visible diffusivity and sample-count updates. | Verified both sliders, keyboard endpoints, zero-time values and reload defaults. The figure uses direct settings and has no playback or RNG. |
| MathJax, layout, links and browser errors | Fresh generated test and routed supplement passed at 1280/768/390/320 px. 226 math containers were present after expansion at each width. No unrendered marked math, MathJax errors or page-width overflow. Generated search and local anchors passed. Bibliography and cross-reference evidence was reused because link and manuscript sources are unchanged. | Reused hash-matched reader, cross-reference and four-width records. The routed control supplement rechecked page width and captured figures. Both supplements recorded no page or console errors within scope. |
| Pedagogy | The labs retain their distinct initial-state, smoothing, trajectory and sampling explanations. The readout correction closes the visible-value requirement in SPECIFICATION.md. | The caption identifies the reference measure, fixed drift/volatility/initial value, and the meaning of all four curves. The accompanying example explains the change of measure in the mathematical model. |
| Hosted and physical-device evidence | No positive CI evidence on the exact recovery SHA from the read-only connector. No hosted preview or physical-device run was available in this batch. These remain separate release checks. | Same limitation. |
| Recommended official task status | Complete, pending ledger approval. | Complete, pending ledger approval. |

The archived development run was reused at the component level. Its raw log hashes match,
and its source inputs match the recovery commit except for two audit bookkeeping scripts
outside runtime. Since this batch changes the Chapter 19 lab source, the archived lab-specific
browser result is historical. Fresh tests cover the changed behavior. Chapter 19 is the only
manuscript containing lab markers. Chapter 27's figure and all manuscript and link inputs are
unchanged. The full development gate was not rerun.

The initial Chapter 19 supplement failed because its test parser consumed punctuation after the
standard error. The raw failure is retained. The corrected harness and the unchanged generated
test both pass on the final inputs.

Exact external locators for Chapter 19's further reading remain open and are already marked
as such in SOURCE_LEDGER.md. The manuscript does not assert exact correspondence. Existing
evidence supports the in-book arguments and does not establish human certification.

## Reproduction

From the recovery checkout with the local readout delta present, use the Python environment
with Beautiful Soup and Playwright and system Chromium.

```sh
repo=$PWD
dest=$repo/audits/integration-batch1
stage=$(mktemp -d)
git archive 26ffd365f8fd55650f2e1dea3b88f3783ecc2223 build.py assets src tests/browser.py tests/generated.py | tar -x -C "$stage"
cp assets/labs.js "$stage/assets/labs.js"
mkdir -p "$stage/audits"
(cd "$stage" && python -B build.py && python -B tests/generated.py)
python -B "$dest/check_controls.py" "$stage" "$dest" 19
python -B "$dest/check_controls.py" "$stage" "$dest" 27
```

## Resume

Review and approve ledger-proposal.json. Applying it would make ch20-manuscript the
first ready task in the scheduler and also unblock ch28-manuscript. Batch 1 ends here.
