# Session recovery
Start a new session with: Resume the Stochastic Analysis textbook at https://github.com/chanpiset-dev/stochastic-analysis. Read MASTER_PROMPT.md and PROJECT_STATE.md on feature/chapter-01 (or the latest explicitly authorized development branch). Follow linked standards, decisions, active batch plan and quality gates. Verify actual head, PR and logs. Continue only authorized work; update project state and audit evidence before ending. Never merge or modify production without explicit approval.
At handoff: commit coherent work, record branch/head, completed and remaining tasks, approval scope, evidence links, known issues and exact next action. Do not depend on chat history. If source access fails, report it and request access rather than inventing status.

Read CODEX_EXECUTION.md, AUTONOMOUS_PROTOCOL.md and tasks/textbook.json. Reconcile task evidence with actual git history. Resume first ready task; do not rerun completed work unless evidence is stale or regression requires it.

Run python scripts/next_task.py; verify authorization and evidence. A running task after interruption is recoverable, not complete. Historical Part I ledger is retained for provenance only.

## Latest execution recovery

Use the pushed feature/chapter-01 branch, draft PR #2. The author explicitly authorized textbook execution through the final integrated preview. Parts I–II (Chapters 1–11), Appendices A–E, and the infrastructure gates are complete in the master ledger. Preserve the completed work and use the scheduler for Part III.

Chapter 1's independent proof review and manuscript corrections are in audits/chapter01-review.md. The author supplied the preliminary Tao PDF and its exact result locators are recorded in SOURCE_LEDGER.md. Keep the reference PDF out of the repository. Run `python scripts/next_task.py` for the current eligible task. Keep hosted and physical browser evidence separate from local Chromium results.

The Part I preview was deployed by the designated preview-only repository. See audits/part01-preview.md for the source commit, CI and Pages run. The PR artifact workflow is separate. When a later part milestone is eligible, follow AUTONOMOUS_PROTOCOL.md and verify its deployment SHA separately.

See audits/part02-preview.md for the verified Part II source and Pages run.

## Part III recovery checkpoint

Part III is complete and previewed. The exact source is bed364a1a410fcd343033b1f151d896dac616470, the preview-only pin is 121d0bbd7125c51fad6f77d4867d6604fcdeb06e, and Pages run 46218712454 deployed successfully. See audits/part03-preview.md. Chapters 12–18 and Appendix F have completed their individual gates. The hosted check returned HTTP 403 from the cloud proxy, with local Chromium audit evidence committed.

The scheduler now selects the Chapter 19 audit of the retained heat-equation manuscript. Preserve the approved figures and assess its exact references. Continue the master dependency graph through the final integrated preview. Part III should only be rebuilt if new evidence requires it.
