# Reproduce the targeted checks

Use Python with Beautiful Soup and Playwright, Chromium, and SciPy for the independent escape quadrature. The logs identify commands, environment and exit codes. From the checkpoint:

    repo=$PWD
    stage=$(mktemp -d)
    evidence=$(mktemp -d)
    git archive HEAD | tar -x -C "$stage"
    (cd "$stage" && python -B build.py)
    for n in 21 22 23 24 25 26 27 28 29 30; do
        (cd "$stage" && python -B "tests/chapter$n.py")
    done
    (cd "$stage" && python -B tests/batch24_extra.py)
    for n in 25 26; do
        python -B audits/integration-batch3b/check_routed.py "$stage" "$evidence" "$n"
    done
    python -B audits/pedagogical-review/batch-pc/check_reader.py "$stage" "$evidence"
    python -B audits/pedagogical-review/batch-pc/check_playback.py "$stage"
    python -B audits/pedagogical-review/batch-pc/check_academic_binding.py "$repo" "$stage" "$evidence/academic-binding.json"
    python -B audits/pedagogical-review/batch-pc/check_market.py
    python -B audits/pedagogical-review/batch-pc/capture_figures.py "$stage" "$evidence"
    python -B scripts/next_task.py

The executed stage used the incoming P-B archive overlaid with the ten edited chapters and four chapter-specific scripts. The routed reader cases were split into chapters 21–25 and 26–30. The academic binding records the incoming manuscript hashes and preservation of numbered result and proof text. Source and evidence bindings identify the final stage.

The main Python environment lacked SciPy, so the unchanged extra test was rerun using the installed primary Python with SciPy 1.17.0. The routed extra script was invoked separately for 25 and 26 after an initial call omitted the chapter argument. The initial academic binder completed the comparisons and hit a stale variable name when serializing them. The corrected command wrote the results. The initial failed logs are preserved next to the successful runs.

The shared scheduler was inherited byte-for-byte, so P-A and P-B were not rerun. Browsers use local viewport emulation. No full development gate or hosted validation ran for this checkpoint.
