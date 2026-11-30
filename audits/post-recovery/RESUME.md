# Resume point

## Current checkpoint

Batch 1 validation for Chapter 19 and Chapter 27 is approved and recorded in the official ledger. Batch 2 contains the Chapter 20–22 corrections and targeted validation evidence. See [the Batch 2 report](../integration-batch2/REPORT.md) and [its evidence index](../integration-batch2/evidence.json).

All 12 Batch 2 entries are accepted and recorded. The ledger has 40 unfinished integration prerequisites. The scheduler prioritizes `part4-preview`, whose evidence is under [Part IV integration](../part4-integration/). Require current hosted CI, an exact-source preview deployment, and hosted navigation and rendering evidence before closing that task. Track physical-device testing separately.

## Historical recovery checkpoint

Unpack the latest cumulative post-recovery checkpoint and check its sibling SHA-256. The textbook directory contains the corrected manuscript sources, locally rebuilt reader, historical and current evidence, and byte-identical protected gates.

1. Read REPORT.md, review-coverage.json and the linked source-bound reviews. Resolve exact external edition/page mappings where the source copies can be verified and complete individual documentation where current evidence is grouped or qualitative.
2. Review validation-summary.json and the corresponding command and raw log files. Any later source changes invalidate affected checks. Use the existing development gate after rebuilding and the documented figure checks for affected algorithms or controls.
3. When ledger authorization is granted, start with the evidence packages for ch19-validate and ch27-validate, the two dependency-ready blocked integration tasks. Follow integration-blockers.json outward and obtain hosted preview and CI evidence only with explicit authorization. Keep the existing gate and its status checks intact.
4. No mathematical certification, hosted deployment or ledger closure is implied by the local checks.
