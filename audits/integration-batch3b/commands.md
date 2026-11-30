# Targeted reproduction

Run from the checkpoint with Beautiful Soup and Playwright in the Python environment and Chromium installed. Build in a disposable copy.

```sh
repo=$PWD
audit=$repo/audits/integration-batch3b
stage=$(mktemp -d)
git archive HEAD build.py src assets tests | tar -x -C "$stage"
cp "$repo"/src/chapters/{25,26}.html "$stage/src/chapters/"
(cd "$stage" && python -B build.py)
mkdir -p "$stage/evidence"
for n in 25 26; do
  (cd "$stage" && python -B "tests/chapter$n.py")
  python -B "$audit/check_routed.py" "$stage" "$stage/evidence" "$n"
done
python -B "$audit/check_links.py" "$stage"
```

The original logs pair each unchanged unit test with its successful build. The routed harness compares every readout and all 201 SVG points of each curve with independently evaluated mathematical formulas.
