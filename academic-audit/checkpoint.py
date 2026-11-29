"""Write and read back a cumulative textbook checkpoint."""
from hashlib import sha256
import json
from contextlib import ExitStack
from pathlib import Path
import sys
import zipfile

root = Path(__file__).resolve().parents[1]
output = Path(sys.argv[1]).resolve()
assert output.parent != root and not output.is_relative_to(root)
assert not output.exists(), output
assert output.suffix == ".zip"
temporary = output.with_suffix(".zip.partial")
progress = json.loads((root / "academic-audit/ACADEMIC_PROGRESS.json").read_text())
protected = progress["protected_hashes"]
manifest = json.loads((root / "src/manifest.json").read_text())
units = manifest["chapters"] + manifest["appendices"]
assert len(manifest["chapters"]) == 30 and len(manifest["appendices"]) == 8
assert len({u["source"] for u in units}) == 38
assert {u["source"] for u in progress["units"]} == {"src/" + u["source"] for u in units}


def eligible(path):
    return (
        not {".git", "__pycache__", ".pytest_cache", "node_modules", ".venv", "venv"}.intersection(path.parts)
        and not any(part.startswith(".env") for part in path.parts)
        and path.suffix.lower() not in {".zip", ".partial", ".pdf", ".pem", ".key", ".pyc"}
    )


with ExitStack() as stack:
    archive = stack.enter_context(zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED))
    baseline = None
    baseline_members = set()
    if len(sys.argv) == 3:
        baseline_path = Path(sys.argv[2])
        assert sha256(baseline_path.read_bytes()).hexdigest() == progress["baseline_archive_sha256"]
        baseline = stack.enter_context(zipfile.ZipFile(baseline_path))
        baseline_members = set(baseline.namelist())
    for file in sorted(root.rglob("*")):
        relative = file.relative_to(root)
        if file.is_file() and not file.is_symlink() and eligible(relative):
            member = Path("textbook") / relative
            if (baseline is not None and str(member) in baseline_members and
                    relative.parts[0] == "audits" and not str(relative).startswith("audits/academic-autonomous/")):
                original = baseline.read(str(member))
                if original != file.read_bytes():
                    archive.writestr(str(member), original)
                    run_output = Path("textbook/audits/academic-autonomous/current-test-outputs") / relative
                    archive.write(file, run_output)
                    continue
            archive.write(file, member)

with zipfile.ZipFile(temporary) as archive:
    assert archive.testzip() is None
    def member(relative):
        return archive.read(f"textbook/{relative}")
    assert json.loads(member("src/manifest.json")) == manifest
    assert json.loads(member("academic-audit/ACADEMIC_PROGRESS.json")) == progress
    for unit in units:
        assert member(f"src/{unit['source']}").strip()
    for path, expected in protected.items():
        assert sha256(member(path)).hexdigest() == expected, path
    official = {n.removeprefix("textbook/") for n in archive.namelist() if n.startswith("textbook/tasks/")}
    assert official == {p for p in protected if p.startswith("tasks/")}
temporary.replace(output)
digest = sha256(output.read_bytes()).hexdigest()
output.with_suffix(".zip.sha256").write_text(f"{digest}  {output.name}\n")
print(digest, output)
