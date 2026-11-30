# Resume point

## Current checkpoint

Batch 1 validation for Chapter 19 and Chapter 27 is approved and recorded in the official ledger. Batch 2 contains the Chapter 20–22 corrections and targeted validation evidence. See [the Batch 2 report](../integration-batch2/REPORT.md) and [its evidence index](../integration-batch2/evidence.json).

All 12 Batch 2 entries and `part4-preview` are accepted and recorded. At that checkpoint, the ledger had 39 unfinished integration prerequisites. The [Part IV integration report](../part4-integration/REPORT.md) records the verified source SHA, hosted CI and separate Pages deployment. Physical-device checks and publication approval remain open.

All eight Batch 3A entries and all eight Batch 3B entries are accepted and recorded. Part V preview is complete for Chapters 23–26. The prerequisite counts were 31 before Batch 3B acceptance, 23 after acceptance, and 22 after the preview closure. The [Part V report](../part5-integration/REPORT.md) links the exact reviewed and deployed source, the hosted run, and the public preview. Physical-device checks and final publication approval remain open.

Batch 4 completed the Chapter 28–30 academic and targeted technical checks. Independently review the [Batch 4 report](../integration-batch4/REPORT.md), the chapter evidence and the [unapplied ledger proposal](../integration-batch4/ledger-proposal.json). The official backlog remains 22 and the scheduler still selects `ch28-manuscript`. On approval, verify the guarded proposal and apply justified entries in dependency order. Acceptance of all 12 would leave 10 prerequisites and make `part6-preview` the next scheduled task. Part VI integration, the full development gate, hosted validation and preview require the next authorized execution.

## Historical recovery checkpoint

Unpack the latest cumulative post-recovery checkpoint and check its sibling SHA-256. The textbook directory contains the corrected manuscript sources, locally rebuilt reader, historical and current evidence, and byte-identical protected gates.

1. Read REPORT.md, review-coverage.json and the linked source-bound reviews. Resolve exact external edition/page mappings where the source copies can be verified and complete individual documentation where current evidence is grouped or qualitative.
2. Review validation-summary.json and the corresponding command and raw log files. Any later source changes invalidate affected checks. Use the existing development gate after rebuilding and the documented figure checks for affected algorithms or controls.
3. When ledger authorization is granted, start with the evidence packages for ch19-validate and ch27-validate, the two dependency-ready blocked integration tasks. Follow integration-blockers.json outward and obtain hosted preview and CI evidence only with explicit authorization. Keep the existing gate and its status checks intact.
4. No mathematical certification, hosted deployment or ledger closure is implied by the local checks.
