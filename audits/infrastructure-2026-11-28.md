# Infrastructure checkpoint

Baseline: `0ed5597081bcf7839a0c65a81d538961e5b03c2f`, feature/chapter-01, draft PR #2.

- [CI run 46155761182](https://github.com/chanpiset-dev/stochastic-analysis/actions/runs/46155761182/job/141011943671) shows the Part I quality-gate command failing on `87c03827e79647dc99b0d6c153a841d7a7b4758e`. Viewing the step log requires sign-in. An independent reviewer reproduced a 60-second timeout in the generic browser gate on Chapter 1 at 1280px using that commit, with 40 valid expressions still untouched after the scroll sweep. This is local reproduction evidence.
- The generic browser gate now explicitly queues expanded math through the same serial renderer used by lazy rendering. It still asserts that every main math wrapper has rendered and checks errors, overflow, IDs, links, labels and author display. Loopback HTTP makes browser checks independent of browser local-file policy.
- Appendix entries use `letter`, `title`, `slug` and `source`, with routes under `appendices/`. The real build and browser gate exercise a temporary fixture. It checks title-page contents, section navigation, search, cross-page links in both directions, local references, and numbered proofs and equations. Published content remains Chapters 1 and 19.
- The independent reviewer compared the generated chapter IDs and internal links against the failing baseline and found no removals. Review identified that custom numbered-statement IDs needed to be resolved through the index. The correction uses the actual anchor and the fixture supplies an explicit custom ID.
- Local development gate ran with Python 3.12, Node 22 and Chromium. The build, 31 numerical checks, Chapter 19 generated checks at four widths, Chapter 1 controls at three widths, complete math rendering on both chapters at four widths, and the appendix fixture passed. The generic browser report is stored alongside this audit.
- The previous PR preview upload succeeded at `87c0382` ([run 46155761218](https://github.com/chanpiset-dev/stochastic-analysis/actions/runs/46155761218)). The upload workflow produces a build artifact. The hosted preview returned a proxy 403 here, and the prior artifact run does not establish the hosted deployment revision.

The checkpoint requires remote CI verification. There is no new academic manuscript or milestone deployment in this checkpoint.

## Remote validation

Both runs succeeded on infrastructure commit `20a24cbfa4f78e77644e1d3228223f57761b4a54`: [Textbook validation 46158115445](https://github.com/chanpiset-dev/stochastic-analysis/actions/runs/46158115445) and [PR preview artifact 46158115405](https://github.com/chanpiset-dev/stochastic-analysis/actions/runs/46158115405). The validation workflow invokes the same development gate tested locally.

The later Chapter 1 audit found that different classes of statement could reuse a number and receive an incorrect automatic link. Reference lookup now distinguishes statement types, retains the original IDs, and leaves unmatched types as plain text. The fixture covers a definition, a proposition and an unresolved example that all share the same number.
