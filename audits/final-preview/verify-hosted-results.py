"""Verify the completeness and revision of final preview browser evidence."""

import json
from pathlib import Path
import sys

audit = Path(__file__).resolve().parent
root = audit.parents[1]
ci, suite = map(Path, sys.argv[1:3])
source = json.loads((audit / 'local-build.json').read_text())['source']
assert (ci / 'source-validation-revision.txt').read_text().strip() == source

widths = {1280, 768, 390, 320}
manifest = json.loads((root / 'src/manifest.json').read_text())
units = {str(chapter['number']) for chapter in manifest['chapters']}
units.update(appendix['letter'] for appendix in manifest['appendices'])
browser_rows = json.loads((suite / 'final-hosted/all-units.json').read_text())
assert len(browser_rows) == 152
assert {(row['unit'], row['width']) for row in browser_rows} == {
    (unit, width) for unit in units for width in widths
}
for row in browser_rows:
    assert all(not row[key] for key in
               ('overflow', 'mathErrors', 'duplicateIds', 'broken', 'unlabelled', 'author', 'errors')), row

inventory = json.loads((root / 'audits/pedagogical-review/simulation-inventory.json').read_text())
time_figures = {row['figure'] for row in inventory if row['classification'].startswith('time-dependent')}
all_figures = {row['figure'] for row in inventory}
assert len(all_figures) == 63 and len(time_figures) == 21
playback_rows = [json.loads(line) for line in (suite / 'hosted-playback.log').read_text().splitlines()
                 if line.startswith('{"figure":')]
current_rows = json.loads((suite / 'final-hosted/ch20-routed.json').read_text())
assert len(current_rows) == 4 and all(row['playback'] and not row['errors'] for row in current_rows)
playback_rows.extend(dict(figure='ch20-fig-current', **row) for row in current_rows)
assert len(playback_rows) == 84
assert {(row['figure'].lstrip('#').removeprefix('[data-lab="').removesuffix('"]'), row['width'])
        for row in playback_rows} == {(figure, width) for figure in time_figures for width in widths}
print(f'Source {source}. {len(browser_rows)} hosted reader cases and {len(playback_rows)} playback cases.')
