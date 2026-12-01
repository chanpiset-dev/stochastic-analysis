"""Record accepted prerequisites and exact source drift from the historical previews."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

repo, output = map(Path, sys.argv[1:])
ledger_file = repo / 'tasks/textbook.json'
ledger_bytes = ledger_file.read_bytes()
tasks = {row['id']: row for row in json.loads(ledger_bytes)['tasks']}
review = tasks['global-review']
assert review['status'] == 'pending'
prereqs = [tasks[task_id] for task_id in review['depends']]
assert len(prereqs) == 14 and all(row['status'] == 'complete' for row in prereqs)
unit_status = {}
for label, path, criteria in [
    ('formal', 'audits/global-review/coverage.json', 'areas'),
    ('pedagogical', 'audits/pedagogical-review/coverage.json', 'criteria'),
]:
    groups = json.loads((repo / path).read_text())['units']
    assert len(groups) == 38
    assert len({u['unit'] for u in groups}) == 38
    unit_status[label] = dict(matrix=path, units=len(groups),
                              dispositions=Counter(c['status'] for u in groups for c in u[criteria].values()))

preview_drift = []
early_previews = {
    1: ('a81558a142a97f47c2c60a9ec3f84e14ca190e0f', '46213467211'),
    2: ('475f4d0b6ae930042c40c74ac330f8811fbb44a3', '46215983463'),
    3: ('bed364a1a410fcd343033b1f151d896dac616470', '46218712454'),
}
chapters_by_part = (range(1, 7), range(7, 12), range(12, 18), range(18, 23), range(23, 27), range(27, 31))
for number, chapters in enumerate(chapters_by_part, 1):
    if number in early_previews:
        ref, run = early_previews[number]
        path = f'audits/part0{number}-preview.md'
        hosted_run = f'https://github.com/chanpiset-dev/stochastic-analysis-preview/actions/runs/{run}'
    else:
        path = f'audits/part{number}-integration/source-bindings.json'
        binding = json.loads((repo / path).read_text())
        ref = binding.get('reviewed_source') or binding['source_commit']
        hosted_run = binding.get('hosted_run')
        if hosted_run is None:
            hosted_run = json.loads((repo / f'audits/part{number}-integration/hosted-run.json').read_text())['run']
    inputs = [f'src/chapters/{n:02}.html' for n in chapters]
    inputs += ['assets/style.css', 'assets/reader.js', 'assets/scientific.js', 'assets/labs.js']
    changed = []
    for file in inputs:
        prior = subprocess.check_output(['git', '-C', str(repo), 'show', f'{ref}:{file}'])
        if prior != (repo / file).read_bytes():
            changed.append(file)
    preview_drift.append(dict(part=number, source=ref, historical_record=path,
                              historical_hosted_run=hosted_run, changed_inputs=changed,
                              applies_to_final_hosted_build=not changed))

output.write_text(json.dumps(dict(ledger_sha256=sha256(ledger_bytes).hexdigest(),
                                  selected_task=review, accepted_prerequisites=prereqs,
                                  coverage=unit_status, historical_previews=preview_drift), indent=2) + '\n')
print('All 14 prerequisites remain complete. Both 38-unit matrices were preserved.')
for item in preview_drift:
    print('Part', item['part'], 'historical source differences:', ', '.join(item['changed_inputs']))
