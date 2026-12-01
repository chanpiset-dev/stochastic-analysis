# Reproduce Global Batch E

Use Python 3.12 with Beautiful Soup and Playwright, Node, and Chromium. The recorded commands and exit codes are in the logs. Run from the final recovery tree, with the historical commits available for the evidence checks.

    repo=$PWD
    stage=$(mktemp -d)
    evidence=$(mktemp -d)
    git archive HEAD | tar -x -C "$stage"
    mkdir -p "$stage/audits/appendices-gh"
    (cd "$stage" && python -B -u scripts/quality_gate.py --batch textbook --stage development)
    python -B audits/pedagogical-review/batch-pe/check_prior.py
    python -B audits/global-review/batch-e/check_structure.py "$repo" "$stage" "$evidence/structure.json"
    python -B audits/global-review/batch-e/evidence_status.py "$repo" "$evidence/evidence-status.json"
    python -B audits/global-review/batch-e/check_reader_startup.py "$stage"
    python -B audits/global-review/batch-e/check_navigation.py "$stage"
    python -B audits/global-review/batch-e/check_typography.py "$stage" "$evidence"
    python -B audits/pedagogical-review/batch-pe/check_chapters.py "$stage" "$evidence" 18
    for batch in pa pb pc pd; do
        python -B "audits/pedagogical-review/batch-$batch/check_playback.py" "$stage"
    done
    python -B audits/integration-batch1/check_controls.py "$stage" "$evidence" 19
    python -B audits/integration-batch2/check_routed.py "$stage" "$evidence" 20
    python -B scripts/next_task.py
    python -B audits/global-review/batch-e/hash_evidence.py --check

The actual disposable tree began at the verified incoming P-E commit with the single Chapter 18 proof edit overlaid before the gate. The source ledger supplement is documentation. Chapter and appendix test files, reader, playback scripts, and official gate were kept byte-identical. Source and generated-page hashes identify the tested inputs. The full gate uses the original test sequence.

The original P-E timeout log is copied verbatim. The startup diagnostic checks the inlined fixture and the routed page without increasing their deadlines. Its initial assertion expected ten controls instead of nine; four of those nine controls belong to the particle lab. The corrected diagnostic retained the six-trajectory and no-error assertions. The evidence-status helper initially had a working-directory error and subsequently assumed a metadata key common to all previews. Those helper failures are recorded separately from the technical gate.

Browser widths are viewport emulation. In the navigation supplement a synthetic visibility event checks the installed pause handler, followed by actual keyboard navigation and fresh initialization. This does not measure device background scheduling.
