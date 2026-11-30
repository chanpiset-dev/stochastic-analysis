# Integration Batch 2 checkpoint

## Approved Batch 1 ledger changes

The local ledger at checkpoint 061a16134f9e763367d9b698b1084361e40c2b4d matched the approved proposal's precondition hash. Both task IDs, pending statuses and completed implementation dependencies matched. Only ch19-validate and ch27-validate advanced to complete, with the approved evidence strings. The scheduler now reports 108 of 162 tasks complete. ch20-manuscript and ch28-manuscript are dependency-ready. The integration gate still stops at the initial prerequisite check, with 52 unfinished prerequisite entries. See phase-a.json and integration-probe.log.

## Chapters 20–22

Work followed each chapter's manuscript, review, implementation and validation sequence. Chapters 21 and 22 used the preceding chapter's verified work as provisional local dependency evidence. Official closure still requires approval and application in ledger order. No Chapter 23 or 28 work was undertaken.

| Chapter | Mathematical and implementation changes | Validation |
| --- | --- | --- |
| 20 | Verified the exact Gauss–Green input for local mass balance and corrected the reference to the OU density's moments. Playback restarts from the end and the control explains when playback is disabled for reduced motion. | Exact OU moments, flux, detector duality, keyboard, both resets, playback, and 181 expanded math containers at each width. |
| 21 | Proved Borel measurability of the killed operator via dense time samples and the transition kernels. Mapped the deterministic Poisson subproblem to Appendix D, Proposition D.2. | Independent Green quadrature, boundary starts, exit probabilities and means, keyboard endpoints, and 157 expanded math containers at each width. |
| 22 | Restricted the weight to the stopped interval, derived the infinite-horizon elliptic comparison using finite mean exit, and directly verified the constant-potential scalar equation. | Source quadrature, zero potential and horizon, keyboard endpoints, and 205 expanded math containers at each width. |

The unchanged chapter tests, fresh routed checks at 1280/768/390/320 px, and the combined structure check passed. The structure check validated numbering, IDs and local or cross-chapter links. Raw logs, screenshots and exact execution commands are indexed in evidence.json. The earlier independent statement-level review matched the original manuscript hashes. The three chapter review files record the separate pass and specific proof changes. Prior global regression and source-matched numerical evidence was reused for unchanged inputs. The full development gate was not rerun.

## Ledger proposal and open requirements

ledger-proposal.json proposes the 12 manuscript, review, implementation and validation entries for Chapters 20–22. It checks the post-Phase-A ledger hash, IDs, statuses and dependencies. The review recommendations cover the verified proof inputs. Exact edition/page mappings for the contextual Karatzas–Shreve and Evans references remain open where they were not inspected. SOURCE_LEDGER.md identifies the precise Hunter theorem and exact internal dependencies.

Hosted CI, preview deployment, physical-device checks and final publication approval remain open. If the 12 entries are approved and applied, 40 integration prerequisites remain. The scheduler will prioritize part4-preview because all its chapter validations would then be complete. That task requires actual hosted CI and preview evidence and separate authorization for deployment. The first manuscript task ready at that point is ch23-manuscript.

## Reproduce the targeted checks

From the recovery checkout with the recorded local changes, use Python with Beautiful Soup and Playwright plus system Chromium. Run in a disposable copy so generated output and screenshots do not overwrite existing records. See evidence.json for exact original working directories and arguments.

```sh
repo=$PWD
evidence=$repo/audits/integration-batch2
stage=$(mktemp -d)
git archive 061a16134f9e763367d9b698b1084361e40c2b4d build.py assets src tests/chapter20.py tests/chapter21.py tests/chapter22.py tests/batch20_22_structure.py tests/offline_figure.py tests/browser.py | tar -x -C "$stage"
cp assets/chapter20.js "$stage/assets/"
cp src/chapters/{20,21,22}.html "$stage/src/chapters/"
mkdir -p "$stage/audits"
(cd "$stage" && python -B build.py && python -B tests/batch20_22_structure.py)
for chapter in 20 21 22; do
  (cd "$stage" && python -B "tests/chapter$chapter.py")
  python -B "$evidence/check_routed.py" "$stage" "$stage/audits" "$chapter"
done
```
