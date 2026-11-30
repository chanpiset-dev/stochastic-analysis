# Reproduce Global Batch A checks

Use Python with Beautiful Soup and Playwright, Node and installed Chromium. The generated reader stays in a disposable tree.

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
    (cd "$stage" && python -B scripts/quality_gate.py --batch textbook --stage development --structure-only)
    python -B "$repo/audits/global-review/batch-a/check_reader.py" "$stage" "$evidence"

The isolated stage was an archive of the Batch 5 acceptance revision with the final Chapter 1–10 sources copied into it. The logs record exact commands, exit codes and the Python and Chromium versions. The final routed check reused completed Chapter 1–2 cases from the preceding run on the identical generated site. That run encountered a disabled secondary slider in Chapter 3. The updated harness opens the separate-threshold mode by keyboard before testing that control. The initial harness also assumed the Chapter 1 partition control was an image. Its subsequent check verifies the named group and the toggle button. Both attempts are retained. The Chapter 1 accessibility markup changed during those harness adjustments. The final wording check added the mesh and mean-square qualifications to Chapter 9’s introduction. Its targeted test and four routed cases were rerun against the updated manuscript. The other 36 routed cases were reused from identical unit sources and shared assets.
