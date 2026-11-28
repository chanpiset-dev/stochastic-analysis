# Session recovery
Start a new session with: Resume the Stochastic Analysis textbook at https://github.com/chanpiset-dev/stochastic-analysis. Read MASTER_PROMPT.md and PROJECT_STATE.md on feature/chapter-01 (or the latest explicitly authorized development branch). Follow linked standards, decisions, active batch plan and quality gates. Verify actual head, PR and logs. Continue only authorized work; update project state and audit evidence before ending. Never merge or modify production without explicit approval.
At handoff: commit coherent work, record branch/head, completed and remaining tasks, approval scope, evidence links, known issues and exact next action. Do not depend on chat history. If source access fails, report it and request access rather than inventing status.

Read CODEX_EXECUTION.md, AUTONOMOUS_PROTOCOL.md and tasks/textbook.json. Reconcile task evidence with actual git history. Resume first ready task; do not rerun completed work unless evidence is stale or regression requires it.

Run python scripts/next_task.py; verify authorization and evidence. A running task after interruption is recoverable, not complete. Historical Part I ledger is retained for provenance only.

## Latest execution recovery

Use the pushed feature/chapter-01 branch, draft PR #2. The author explicitly authorized textbook execution through the final integrated preview. Infrastructure, Appendix A, and Appendix C are complete in the master ledger. Their audits contain local gates, browser evidence, and observed remote infrastructure and Appendix A workflow runs. Preserve their completed tasks.

Chapter 1's independent proof review and manuscript corrections are in audits/chapter01-review.md. The chapter remains blocked at exact source verification. Obtain the preliminary edition linked in SOURCE_LEDGER.md from the author or another authorized source, since the cloud proxy returned HTTP 403 for the author-linked and file-host URLs. Inspect and record exact located claims and discrepancies without committing the PDF. Reconcile `ch01-review` with the results. Continue using `python scripts/next_task.py`. The next dependent work is Chapter 1 implementation and validation, then the Chapter 2 manuscript. Keep hosted and physical browser evidence separate from local Chromium results.

No part preview or production deployment has been made in this execution. The PR workflow produces a build artifact. When a part milestone is eligible, follow AUTONOMOUS_PROTOCOL.md and verify the designated preview deployment SHA separately.
