# Reproduce the targeted validation

From the Batch 4 checkpoint, use Python with Beautiful Soup and Playwright and install Chromium. Build in a disposable archive to keep generated site files out of the checkpoint.

```sh
repo=$PWD
audit=$repo/audits/integration-batch4
stage=$(mktemp -d)
git archive HEAD | tar -x -C "$stage"
(cd "$stage" && python -B build.py)
for n in 28 29 30; do
    (cd "$stage" && python -B "tests/chapter$n.py")
    python -B "$audit/check_chapter.py" "$stage" "$audit" "$n"
done
```

The chapter runs used the recorded working copy of each chapter and its figure in an isolated archive of the Part V checkpoint. The chapter checkpoints bind the exact tested sources, shared reader, builder and test inputs. The supplementary harness compares all source TeX with generated text before testing the reader in Chromium. It checks navigation, every details element, all rendered equations, exact or independently derived figure values at every supported slider setting, and keyboard endpoints and reload defaults. Each raw log records its command, environment and exit status. The verified widths are browser viewports.
