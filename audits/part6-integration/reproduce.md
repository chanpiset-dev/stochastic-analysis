# Reproduce Part VI validation

Check out `97e378333cdaf8627f891f4db8917a6a77ebe8a8`. Use Python with Beautiful Soup and Playwright, Node, and Chromium. Keep generated files in an isolated copy.

```sh
revision=$(git rev-parse HEAD)
stage=$(mktemp -d)
git archive "$revision" | tar -x -C "$stage"
(cd "$stage" && python scripts/quality_gate.py --batch textbook --stage development)
python audits/part6-integration/preview_build.py "$stage/part6-site"
python audits/part6-integration/preview_browser.py "$stage/part6-site" "$revision" "$stage/browser"
```

The unchanged development gate ran locally on an isolated archive of the Batch 4 checkpoint with the accepted ledger installed. The runtime inputs and ledger match the pinned tree. The preview build was prepared before that pin. The source bindings and build log record the equivalence and the exact marker substitution.

The preview builder preserves the previous cumulative scope and adds Chapters 27–30. It checks internal links and anchors throughout the generated site and compares each Part VI chapter's generated text with all literal manuscript math delimiters. The browser opens each initially collapsed details element via the keyboard, checks visibility and complete MathJax rendering, then closes it again. It checks each figure against its model, reads the associated numeric outputs, verifies keyboard endpoints and reload defaults, and checks expanded and collapsed layout for overflow and browser errors. All four viewport widths are Chromium emulation. The deeper chapter-specific checks are bound in the Batch 1 and Batch 4 evidence.

The hosted workflow in the separate preview repository is retained as preview-workflow.yml. It runs the unchanged development gate before Pages build and deployment, waits for the pinned marker, and runs the same browser check against the public URL. The cloud proxy rejected the direct local URL probe with CONNECT 403 and curl exit 56. Public checks run from GitHub Actions.
