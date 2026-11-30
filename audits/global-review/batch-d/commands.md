# Reproduce Batch D validation

From the final recovery checkpoint, use the same Python environment for the build, unchanged tests and supplements. It needs Beautiful Soup, Playwright and Chromium. The recorded environment used Python 3.12.14 and Chromium 156.0.8078.79 on Debian 13.

    repo=$PWD
    stage=$(mktemp -d)
    evidence=$(mktemp -d)
    git archive HEAD | tar -x -C "$stage"
    mkdir -p "$stage/audits/appendices-gh"
    (cd "$stage" && python -B build.py)
    for letter in A B C D E F G H; do
        (cd "$stage" && python -B "tests/appendix$letter.py")
    done
    (cd "$stage" && python -B tests/appendix_infrastructure.py)
    (cd "$stage" && node tests/numerical_test.js)
    python -B "$repo/audits/global-review/batch-d/check_reader.py" "$stage" "$evidence"
    python -B "$repo/audits/global-review/batch-d/check_registry.py" "$stage" "$evidence/registry.json"
    python -B scripts/next_task.py

The executed stage used an archive of the incoming Batch C checkpoint with the edited appendix manuscripts overlaid. The final tested bytes and generated appendix page hashes are in source-bindings.json. The infrastructure test builds its own synthetic fixture. The build and G and H tests were rerun against the final registry wording. The earlier G and H logs are retained for provenance. A–F had already finished their unchanged unit tests before this wording-only edit.

The A–F reader rows were retained when the initial run reached G with inventory computed from its earlier wording. That run is preserved in reader-a-f.log. The final reader run used the final staged build and passed the prior log as an optional fourth argument to the harness. The shell's raw command echo split that argument onto a second line. The exact command was:

    /workspace/scratch/stochastic-analysis-tools/venv/bin/python -B /workspace/work/github-academic-recovery/audits/global-review/batch-d/check_reader.py /tmp/stochastic-batch-d.SpGE6efN /workspace/work/github-academic-recovery/audits/global-review/batch-d /workspace/work/github-academic-recovery/audits/global-review/batch-d/reader-a-f.log

The harness checked the retained counts against the final generated inventory before running G–H. The final reader.json aggregates all 32 viewport results. A fresh reproduction can run all eight without the optional resume argument.
