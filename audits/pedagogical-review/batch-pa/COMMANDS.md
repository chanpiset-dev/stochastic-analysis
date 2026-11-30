# Reproduce the targeted evidence

Use Beautiful Soup and Playwright with Chromium. The execution used Python 3.12.14, Chromium 156.0.8078.79 and Node v24.22.3. From the recovery checkpoint:

    repo=$PWD
    stage=$(mktemp -d)
    evidence=$(mktemp -d)
    git archive HEAD | tar -x -C "$stage"
    (cd "$stage" && python -B build.py)
    for n in 01 02 03 04 05 06 07 08 09 10; do
        (cd "$stage" && python -B "tests/chapter$n.py")
    done
    (cd "$stage" && node tests/numerical_test.js)
    (cd "$stage" && python -B tests/generated.py)
    python -B audits/pedagogical-review/batch-pa/check_reader.py "$stage" "$evidence"
    python -B audits/pedagogical-review/batch-pa/check_playback.py "$stage"
    python -B audits/pedagogical-review/batch-pa/check_academic_binding.py "$repo" "$stage" "$evidence/academic-binding.json"
    python -B audits/pedagogical-review/batch-pa/inventory.py "$repo" "$evidence/simulation-inventory.json"
    python -B scripts/next_task.py

The execution archived the verified Batch D commit, overlaid the ten edited chapter sources and five edited scripts, and built them in an isolated workspace. The first routed run was interrupted after revisions to Chapters 1, 4 and 8. Its partial log is retained for provenance. The final build and chapter-specific reruns for those units are recorded in the corresponding final logs. The final routed runs selected Chapters 1–5 and 6–10 separately, then combined their output. Their source, shared assets and built pages are bound in source-bindings.json.

The controlled-clock test ran before the last text-only revisions to Chapters 1, 4 and 8. The pages and scripts used by playback tests match their final inputs. Numerical and generated-reader tests use unchanged computations and the same final bytes of the shared script. The historical Global Batch A and D evidence was verified at the incoming revision because its manifests include historical continuation files. Tests used browser emulation.
