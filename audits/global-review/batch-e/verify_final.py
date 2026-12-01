"""Confirm the full gate's saved matrix and bind its artifacts to tested inputs."""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys

stage = Path(sys.argv[1])
out = Path('audits/global-review/batch-e')

def read(path):
    return json.loads(path.read_text())

def sha(path):
    return sha256(path.read_bytes()).hexdigest()

def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

assert (out / 'development.log').read_text().splitlines()[-1] == 'Exit code: 0'
expected_widths = {1280, 768, 390, 320}
result_path = stage / 'audits/all-chapters-results.json'
pages = read(result_path)
assert len(pages) == 152
assert {row['unit'] for row in pages} == {str(n) for n in range(1, 31)} | set('ABCDEFGH')
for unit in {row['unit'] for row in pages}:
    assert {row['width'] for row in pages if row['unit'] == unit} == expected_widths
for row in pages:
    assert not any(row[key] for key in ('overflow', 'mathErrors', 'duplicateIds', 'broken',
                                        'unlabelled', 'author', 'errors')), row

playback = []
for label, expected in [('pa', 16), ('pb', 44), ('pc', 16), ('pd', 4)]:
    lines = (out / f'playback-{label}.log').read_text().splitlines()
    assert lines[-1] == 'Exit code: 0', label
    rows = [json.loads(line) for line in lines if line.startswith('{"figure":')]
    assert len(rows) == expected
    playback.extend(rows)
current = read(stage / 'final-evidence/ch20-routed.json')
assert len(current) == 4 and all(row['playback'] and not row['errors'] for row in current)
playback.extend(dict(figure='ch20-fig-current', **row) for row in current)
figures = {}
for row in playback:
    key = row['figure'].lstrip('#').removeprefix('[data-lab="').removesuffix('"]')
    widths = figures.setdefault(key, set())
    assert row['width'] not in widths
    widths.add(row['width'])
inventory = read(Path('audits/pedagogical-review/simulation-inventory.json'))
expected_figures = {row['figure'] for row in inventory if row['classification'].startswith('time-dependent')}
assert set(figures) == expected_figures
assert all(widths == expected_widths for widths in figures.values())
write(out / 'playback.json', playback)
for path, name in [
    (result_path, 'all-chapters-results.json'),
    (stage / 'audits/generated-results.json', 'chapter19-generated-results.json'),
    (stage / 'tests/numerical-results.json', 'numerical-results.json'),
    (stage / 'audits/appendices-gh/browser.json', 'appendix-gh-browser.json'),
    (stage / 'final-evidence/19-controls.json', 'chapter19-routed.json'),
    (stage / 'final-evidence/ch20-routed.json', 'chapter20-routed.json'),
    (stage / 'final-evidence/reader/reader.json', 'chapter18-reader.json'),
    (stage / 'audits/paths-390.png', 'chapter19-particles-390.png'),
    (stage / 'audits/appendices-gh/replay-390.png', 'appendix-h-replay-390.png'),
]:
    shutil.copyfile(path, out / name)

paths = subprocess.check_output(
    ['git', 'ls-files', '-z', '.github', 'src', 'assets', 'tests', 'scripts', 'tasks', 'QUALITY_GATES.md', 'build.py']
).decode().split('\0')
source = {}
for path in sorted(filter(None, paths)):
    source[path] = sha(Path(path))
    assert source[path] == sha(stage / path), path
generated = {str(path.relative_to(stage)): sha(path) for path in sorted((stage / 'docs').glob('*/*/index.html'))}
assert len(generated) == 38
for name in ('docs/index.html', 'docs/assets/style.css', 'docs/assets/search-index.js',
             'docs/assets/reader.js', 'docs/assets/scientific.js', 'docs/assets/labs.js',
             'docs/assets/vendor/tex-svg.js'):
    generated[name] = sha(stage / name)
write(out / 'source-bindings.json', dict(
    baseline='41aae0e88bec2afc57ecb3026559cdbfe9156264',
    tested_input_hashes=source,
    built_unit_hashes=generated,
    reference_only_hashes={p: sha(Path(p)) for p in (
        'SOURCE_LEDGER.md', 'audits/global-review/coverage.json', 'audits/pedagogical-review/coverage.json',
        'audits/pedagogical-review/simulation-inventory.json'
    )},
))
print(f'{len(pages)} full-gate browser cases, {len(playback)} playback cases, {len(source)} tested input hashes.')
