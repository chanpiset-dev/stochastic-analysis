# Targeted reproduction

Use a disposable copy of the repository inputs with the Chapter 23–24 source changes present. The source build writes to docs in that copy. Python needs Beautiful Soup for the build and static checks, Playwright for the browser checks, and SciPy for Chapter 24's separate quadrature reference.

```sh
repo=$PWD
audit=$repo/audits/integration-batch3a
stage=$(mktemp -d)
git archive HEAD build.py src assets tests | tar -x -C "$stage"
cp "$repo"/src/chapters/{23,24}.html "$stage/src/chapters/"
cp "$repo/assets/chapter24.js" "$stage/assets/"
(cd "$stage" && python -B build.py)
(cd "$stage" && python -B tests/chapter23.py && python -B tests/chapter24.py)
mkdir -p "$stage/evidence"
python -B "$audit/check_routed.py" "$stage" "$stage/evidence" 23
python -B "$audit/check_routed.py" "$stage" "$stage/evidence" 24
python -B "$audit/check_links.py" "$stage"
```

The original runs used the project Python virtual environment except for the Chapter 24 routed check, which used the installed Codex Python with SciPy 1.17.0. The two unit logs include their corresponding successful build commands.
