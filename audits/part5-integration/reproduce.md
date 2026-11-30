# Reproduce Part V validation

Run from source commit `65ff5dd09ea818a1744b98ff420ae6b345a6b332`. The full development gate writes generated files, so run it in an isolated archive. Use Python with Beautiful Soup and Playwright, Node, and Chromium.

```sh
revision=$(git rev-parse HEAD)
stage=$(mktemp -d)
git archive "$revision" | tar -x -C "$stage"
(cd "$stage" && python scripts/quality_gate.py --batch textbook --stage development)
python audits/part5-integration/preview_build.py "$stage/part5-site"
python audits/part5-integration/preview_browser.py "$stage/part5-site" "$revision" "$stage/browser"
```

The browser uses Chromium and tests at 1280, 768, 390 and 320 px. It verifies the source marker, navigates from the title page, opens and typesets every proof, checks TeX delimiters outside the rendered nodes, samples all seven figure readouts at keyboard endpoints, verifies restoration of defaults on reload, and checks overflow and console errors. The chapter harnesses supply the broader numerical sweeps. The double-well references for 0.1 and 1.0 come from the independent `escape_references()` quadrature in the Batch 3A harness.

The isolated preview workflow is retained as preview-workflow.yml. GitHub Actions runs the same development command, builds from its exact checkout, deploys to the preview repository's Pages environment and runs the browser command against the published URL. The local direct request to the preview marker failed at the network proxy with CONNECT 403, curl exit 56 and HTTP 000. The workflow provides the public-route evidence. Chromium viewport checks are browser emulation.
