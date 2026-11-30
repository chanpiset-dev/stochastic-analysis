# Reproduce Batch B validation

Use Python with Beautiful Soup and Playwright and installed Chromium. Build in a disposable archive to keep generated output out of the checkout.

    repo=$PWD
    stage=$(mktemp -d)
    evidence=$(mktemp -d)
    git archive HEAD | tar -x -C "$stage"
    (cd "$stage" && python -B build.py)
    for n in 11 12 13 14 15 16 17 18 20; do
        (cd "$stage" && python -B "tests/chapter$n.py")
    done
    python -B "$repo/audits/global-review/batch-b/check_reader.py" "$stage" "$evidence"
    python -B "$repo/audits/integration-batch1/check_controls.py" "$stage" "$evidence" 19
    python -B "$repo/audits/integration-batch2/check_routed.py" "$stage" "$evidence" 20

The recorded stage was an archive of the Batch A checkpoint with the ten updated manuscripts copied in. The staged build, styles, reader and numerical algorithms match the recovery sources. The exact Python, browser, commands and exit codes are in the logs. The routed checks use Chromium viewport emulation.
