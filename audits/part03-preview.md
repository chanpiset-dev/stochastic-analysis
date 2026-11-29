# Part III integrated preview

## Validated source

- Textbook branch feature/chapter-01 and immutable source bed364a1a410fcd343033b1f151d896dac616470.
- Part III covers Chapters 12–17. Chapter 18 and Appendix F also passed their independent mathematical reviews and local regression before inclusion. The previously published Chapter 19 heat-equation benchmark carries over.
- The full textbook development gate exited successfully on the immutable source. It exercised the targeted chapter and appendix tests, all published pages and expanded proofs at 1280, 768, 390 and 320 px, and appendix navigation and search. The final viewport evidence is in part03-release-browser-results.json.
- The build produced 26 HTML pages, with Chapters 1–19, Appendices A–F and the title page. A static walk resolved 114 cross-page link occurrences, including fragment targets, and found UM Chanpiset only on the title page.
- The editorial correction made theorem statements visible and moved proofs into expandable sections in Chapters 14–18. A standalone 390 px check confirmed that the Chapter 14 statement starts visible and its proof opens with Enter. See part03-expanded-proof.png.
- [GitHub textbook validation 46218292241](https://github.com/chanpiset-dev/stochastic-analysis/actions/runs/46218292241) and [PR preview artifact 46218292234](https://github.com/chanpiset-dev/stochastic-analysis/actions/runs/46218292234) both succeeded on the exact revision.

## Deployment

- Preview-only workflow pin 121d0bbd7125c51fad6f77d4867d6604fcdeb06e in chanpiset-dev/stochastic-analysis-preview.
- [Pages run 46218712454](https://github.com/chanpiset-dev/stochastic-analysis-preview/actions/runs/46218712454) and [deployment job 141208484332](https://github.com/chanpiset-dev/stochastic-analysis-preview/actions/runs/46218712454/job/141208484332).
- Attempts to inspect the hosted revision directly returned HTTP 403 from the cloud proxy. Local Chromium evidence is recorded separately from hosted and physical device checks. [Preview URL](https://chanpiset-dev.github.io/stochastic-analysis-preview/)

The Pages job completed with success on checkout, Chapter 1 smoke and deployment.
