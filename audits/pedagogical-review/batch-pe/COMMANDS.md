# Targeted validation

Use Python with Beautiful Soup and Playwright, system Chromium, and Node. The logs record the exact commands and versions. From the checkpoint:

    repo=$PWD
    stage=$(mktemp -d)
    evidence=$(mktemp -d)
    git archive HEAD | tar -x -C "$stage"
    mkdir -p "$stage/audits/appendices-gh"
    (cd "$stage" && python -B build.py)
    for n in 03 06 12 13 15 18 21 26 29 30; do
        (cd "$stage" && python -B "tests/chapter$n.py")
    done
    (cd "$stage" && python -B tests/appendixH.py)
    (cd "$stage" && python -B tests/generated.py)
    (cd "$stage" && node tests/numerical_test.js)
    python -B audits/pedagogical-review/batch-pe/check_integration.py "$repo" "$stage" "$evidence/integration.json"
    python -B audits/pedagogical-review/batch-pe/check_prior.py
    python -B audits/pedagogical-review/batch-pe/check_chapters.py "$stage" "$evidence" 3 6 8 12 13 15 18 19 21 26 29 30
    python -B audits/global-review/batch-d/check_reader.py "$stage" "$evidence"
    python -B audits/global-review/batch-d/check_registry.py "$stage" "$evidence/registry.json"
    python -B audits/pedagogical-review/batch-pe/capture_sidebar.py "$stage" "$evidence"
    for batch in pa pb pc pd; do
        python -B "audits/pedagogical-review/batch-$batch/check_playback.py" "$stage"
    done
    python -B audits/integration-batch1/check_controls.py "$stage" "$evidence" 19
    python -B audits/integration-batch2/check_routed.py "$stage" "$evidence" 20
    python -B scripts/next_task.py

The executed stage archived the P-D checkpoint and overlaid the changed manuscripts and reader stylesheet. Static inspection compared all 38 units. Browser cases were grouped to keep their logs separate. All modified manuscripts and representatives across the six parts and eight appendices were covered. Chapter 19 and 20 checks use their existing supplemental suites. The full development gate was reserved for Global Batch E. Browser width evidence is viewport emulation.

The first generated-reader run timed out waiting for the Chapter 19 particle controls. Its log is retained as generated-initial.log. The unchanged command passed on retry against the same staged source.
