# Part IV integration checkpoint

## Batch 2 acceptance

Accepted the 12 entries for Chapters 20–22 from the reviewed proposal in dependency order. The precondition ledger hash, every task ID and status, and all completed upstream dependencies matched. The evidence index matched 20 test inputs and every recorded artifact. Unfinished integration prerequisites moved from 52 to 40.

ACADEMIC.md records the integrated dependencies and conventions across Chapters 18–22. Verified essential inputs include the in-book Itô and Markov theorems, the interval Poisson result in Appendix D, and Hunter's exact divergence theorem. The unverified exact locators for Karatzas–Shreve and Evans remain contextual, as stated in SOURCE_LEDGER.md. No proof uses them as premises.

## Local and hosted results

| Check | Verified result |
| --- | --- |
| Unchanged development gate | Exit zero locally and on GitHub Actions. Both ran 152 viewport cases. The logs record 31/31 numerical checks, chapter and appendix tests, and the appendix infrastructure fixture. |
| Part IV integration and preview build | 516 internal link occurrences resolved in a 29-page preview covering Chapters 1–22, Appendices A–F, and the title page. The build used the existing builder against an isolated scoped manifest. |
| Part IV local browser checks | All 20 chapter-and-width cases passed at 1280, 768, 390 and 320 px. Each passed contents navigation, expanded proof MathJax, keyboard or interactive figure checks, and viewport containment. |
| Hosted CI and Pages | GitHub Actions completed successfully in the separate preview repository. The unchanged development gate was required before building and deploying the preview. |
| Public preview | The hosted Chromium run loaded the public site, checked the exact source marker, and repeated all 20 chapter-and-width cases for navigation, figure behavior, expanded mathematics, and layout. |

The accepted Batch 2 corrections are the Chapter 20 mass-balance source mapping and playback fix, the Chapter 21 killed-operator measurability proof, and the Chapter 22 stopped-weight and finite-horizon proof clarifications. This integration needed no additional manuscript, figure, or shared asset corrections. The new scripts prepare the scoped preview and verify it. The existing preview deployment workflow, in its own repository, now requires the unchanged development command before Pages deployment and checks the live preview afterwards. The source repository's quality gates and workflows remain byte-for-byte identical.

The reviewed, CI-tested and deployed source is **46627f05fce7a84b940b1bb8987f8d953e6383fd**. The preview workflow was pinned in the preview repository at **c10f983c8d050d96cf204693103e3ae4bb4e31cf**. The final recovery commit adds evidence and closes the ledger entry. Its manuscript and assets are the same as the deployed source.

- [Hosted CI, Pages deployment and browser verification](https://github.com/chanpiset-dev/stochastic-analysis-preview/actions/runs/46353910493)
- [Public Part IV preview](https://chanpiset-dev.github.io/stochastic-analysis-preview/)
- [Deployed source marker](https://chanpiset-dev.github.io/stochastic-analysis-preview/source-revision.txt)

## Evidence and remaining work

Raw logs and screenshots are saved in development.log, hosted-ci/, local-browser/, and hosted-browser/. hosted-run.json retains GitHub's job conclusions and artifact hashes. source-bindings.json identifies the unchanged gate inputs and local checks. closure.json records the final evidence hashes and ledger count.

The production main ref was verified before and after as a1e25232042f5c027037317890e252e3781d7e4d. Only the recovery branch in the source repository and the existing Actions workflow in the separate preview repository were written. Production settings were untouched. The previous author-confirmed main /docs configuration was reused. This environment's GitHub API access returned HTTP 403, so there was no fresh independent settings readback. Public browser checks ran from GitHub Actions because the local proxy denied direct access to GitHub Pages.

Part4-preview is complete. Physical-device checks and final publication approval remain open. The official ledger has 39 unfinished integration prerequisites. The scheduler's next task is ch23-manuscript, which was not started.
