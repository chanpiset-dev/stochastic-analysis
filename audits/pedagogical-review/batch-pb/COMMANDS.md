# Reproduce targeted Batch P-B checks

Use Python with Beautiful Soup and Playwright, a system Chromium and Node. The raw logs identify the exact invocation and versions. From the checkpoint:

    repo=$PWD
    stage=$(mktemp -d)
    evidence=$(mktemp -d)
    git archive HEAD | tar -x -C "$stage"
    (cd "$stage" && python -B build.py)
    for n in 11 12 13 14 15 16 17 18 20; do
        (cd "$stage" && python -B "tests/chapter$n.py")
    done
    (cd "$stage" && node tests/numerical_test.js)
    (cd "$stage" && python -B tests/generated.py)
    python -B audits/pedagogical-review/batch-pb/check_reader.py "$stage" "$evidence"
    python -B audits/pedagogical-review/batch-pb/check_playback.py "$stage"
    python -B audits/pedagogical-review/batch-pb/capture_figures.py "$stage" "$evidence"
    python -B audits/pedagogical-review/batch-pa/check_playback.py "$stage"
    python -B audits/integration-batch1/check_controls.py "$stage" "$evidence" 19
    python -B audits/integration-batch2/check_routed.py "$stage" "$evidence" 20
    python -B audits/pedagogical-review/batch-pb/check_academic_binding.py "$repo" "$stage" "$evidence/academic-binding.json"
    python -B scripts/next_task.py

The executed build used a disposable archive of the P-A revision overlaid with the ten edited manuscripts and nine scripts. Initial reader runs identified an unescaped inequality in a new paragraph. The final build escaped the inequality and aligned the new math markup with the established template. Final reader runs used the final build, with Chapters 11–15 and 16–20 checked separately. Earlier figure-only runs used identical figure controls, algorithms and assets. The final reader results retain both groups. In the academic binding check, the initial extractor missed Chapter 19's equation-first result labels. The final extractor includes those labels.

The numerical suite exercises the actual shared seed and mathematical routines. The approved Chapter 19 and 20 tests also exercise exact and independent benchmark values. The playback supplement uses an installed browser clock to check the deterministic state before and after a prescribed number of ticks. No full development gate or hosted test was used. Width checks use viewport emulation.
