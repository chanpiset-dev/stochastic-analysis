# Part V integration checkpoint

## Batch 3B acceptance and mathematical integration

All eight Chapter 25–26 entries were accepted in G1–G4 dependency order. The ledger precondition, proposal guards, 16 source and test inputs and 32 evidence artifacts matched. The Batch 3A input and evidence hashes matched as well. The remaining integration prerequisites decreased from 31 to 23, and the scheduler selected part5-preview. See batch3b-acceptance.json and scheduler-after-batch3b.json.

ACADEMIC.md records the integration of Chapters 23–26. It checks Gibbs invariance and stopped exit estimates, branching lifetime and nonexplosion, absorption and the scope of uniqueness in law, and transport uniqueness and mass balance. The Chapter 26 proof of Proposition 26.3 had two unescaped less-than signs. HTML parsing hid part of the proof and left raw TeX. Escaping both signs restored the text and mathematics without changing the proof. The initial failure is retained in raw-tex-initial.log. The earlier local development run was stopped when this correction made its input stale. The executable gates, shared assets and figures are unchanged.

## Validation and deployment

The reviewed source is 65ff5dd09ea818a1744b98ff420ae6b345a6b332. The scoped build resolved 555 internal links across 33 pages, retaining Chapters 1–26, Appendices A–F and the title page. All 16 Part V chapter-and-width cases passed locally at 1280, 768, 390 and 320 px. Each figure passed keyboard endpoints, readout checks and restoration of its defaults on reload. The browser reported no raw TeX, MathJax errors, console errors or page overflow. The seven figures are deterministic. Chapter 24's double-well readout is a numerical approximation, checked against independent quadrature.

Both unchanged development gates passed. Each recorded 31/31 numerical checks and 152 generic viewport cases, plus chapter-specific tests and appendix infrastructure checks. The hosted run executed the gate before building and deploying. GitHub's Pages artifact matched all 77 files of the local scoped build byte for byte. The hosted Chromium run verified the public marker for the exact source and passed all 16 chapter-and-width cases, including figure controls and expanded proofs, with zero browser or raw TeX errors. Local Chromium was 156.0.8078.79. Hosted Chromium was 158.0.8127.0.

- [Hosted CI, deployment and browser results](https://github.com/chanpiset-dev/stochastic-analysis-preview/actions/runs/46358680117)
- [Public Part V preview](https://chanpiset-dev.github.io/stochastic-analysis-preview/)
- [Deployed source marker](https://chanpiset-dev.github.io/stochastic-analysis-preview/source-revision.txt)

## Closure and remaining work

The Part V preview used source 65ff5dd09ea818a1744b98ff420ae6b345a6b332 and workflow commit 94f97b5abe9e8d805c8e7dd3980b1ba68000ff51 in the separate preview repository. Production main remained at a1e25232042f5c027037317890e252e3781d7e4d. The existing author-confirmed main /docs configuration was reused. Production settings received no writes. The local proxy rejected direct Pages access, so public verification ran in GitHub Actions.

Part5-preview is complete. The ledger and scheduler show 22 remaining integration prerequisites and select ch28-manuscript next. That task has not been started. Physical-device checks, contextual bibliography verification where still open, and final publication approval remain separate. No Part V milestone blocker remains.

Raw logs, screenshots and source fingerprints are indexed in closure.json, hosted-run.json, pages-artifact.json and source-bindings.json. Reproduction commands are in reproduce.md.
