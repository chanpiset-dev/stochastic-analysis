# Reproduce the targeted checks

Use Python with Beautiful Soup and Playwright, Chromium, and Node. From the recovery checkpoint:

    repo=$PWD
    stage=$(mktemp -d)
    evidence=$(mktemp -d)
    git archive HEAD | tar -x -C "$stage"
    mkdir -p "$stage/audits/appendices-gh"
    (cd "$stage" && python -B build.py)
    for unit in A B C D E F G H; do
        (cd "$stage" && python -B "tests/appendix$unit.py")
    done
    (cd "$stage" && python -B tests/appendix_infrastructure.py)
    (cd "$stage" && node tests/numerical_test.js)
    python -B audits/global-review/batch-d/check_reader.py "$stage" "$evidence"
    python -B audits/global-review/batch-d/check_registry.py "$stage" "$evidence/registry.json"
    python -B audits/pedagogical-review/batch-pd/check_bindings.py "$repo" "$stage" "$evidence/academic-binding.json"
    python -B audits/pedagogical-review/batch-pd/check_playback.py "$stage"
    python -B scripts/next_task.py

The executed stage used an archive of the verified P-C checkpoint overlaid with eight appendix sources and the Appendix D script. The shared scheduler, other figure implementations, quality gates and tests were unchanged. Historical P-C and Global Batch D evidence was verified at its recorded checkpoint. The viewport runs used local Chromium emulation.
