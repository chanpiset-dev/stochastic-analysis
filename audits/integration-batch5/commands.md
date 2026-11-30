# Reproduce Batch 5 validation

Use Python with Beautiful Soup and Playwright and an installed Chromium. Run the following from the recovery checkpoint. The archive keeps generated pages and test artifacts out of the source checkout.

    repo=$PWD
    evidence=$(mktemp -d)
    stage=$(mktemp -d)
    git archive HEAD | tar -x -C "$stage"
    mkdir -p "$stage/audits/appendices-gh"
    (cd "$stage" && python -B build.py)
    (cd "$stage" && python -B tests/appendixG.py)
    (cd "$stage" && python -B tests/appendixH.py)
    (cd "$stage" && python -B tests/appendix_infrastructure.py)
    python -B "$repo/audits/integration-batch5/check_reader.py" "$stage" "$evidence" G
    python -B "$repo/audits/integration-batch5/check_reader.py" "$stage" "$evidence" H

The actual stage used the Part VI recovery checkpoint and the final Appendix G and H sources. The input hashes in source-bindings.json match that stage and the committed files. Logs preserve the stage path, environment, exact commands and exit codes. The unit browser summary is in appH-unit-browser.json. The routed screenshots and replay samples were generated from actual served pages under the four Chromium viewport widths.
