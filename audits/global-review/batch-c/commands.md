# Reproduce Batch C validation

Use Python with Beautiful Soup and Playwright and an installed Chromium. From the recovery checkpoint, build a disposable copy and run the unchanged chapter tests and the routed reader supplement.

    repo=$PWD
    stage=$(mktemp -d)
    evidence=$(mktemp -d)
    git archive HEAD | tar -x -C "$stage"
    (cd "$stage" && python -B build.py)
    for n in 21 22 23 24 25 26 27 28 29 30; do
        (cd "$stage" && python -B "tests/chapter$n.py")
    done
    python -B "$repo/audits/global-review/batch-c/check_reader.py" "$stage" "$evidence"

The executed stage was an archive of the Batch B checkpoint with the ten final Chapter 21–30 manuscripts copied into it. The source and test fingerprints in source-bindings.json bind the stage to the recovery tree. Logs report the commands, Python and browser versions, exit codes and per-width output. Historical hosted and deeper figure checks were reused on source-matched figure assets. The local browser evidence uses viewport emulation.
