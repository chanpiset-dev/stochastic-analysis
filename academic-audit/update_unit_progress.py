"""Bind reviewed units to their current source and validation artifacts."""
from hashlib import sha256
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
audit = root / 'audits/academic-autonomous'
progress = root / 'academic-audit/ACADEMIC_PROGRESS.json'
data = json.loads(progress.read_text())
units = {u['id']:u for u in data['units']}
digest = lambda file: sha256(file.read_bytes()).hexdigest()

def status(path, inputs):
    if not path.is_file():
        return 'in_progress'
    report = json.loads(path.read_text())
    if report['exit_code'] != 0:
        return 'blocked'
    if any(report['inputs'].get(k) != v for k,v in inputs.items()):
        return 'stale'
    return 'passed'

for name in sys.argv[1:]:
    unit = units[name]
    folder = audit/name
    suffix = name[2:] if name.startswith('ch') else name[-1]
    test = ('chapter' if name.startswith('ch') else 'appendix') + suffix
    asset = {'appC': 'appendix-c', 'appD': 'appendix-d', 'appE': 'appendix-e', 'ch19': 'labs', 'appH': 'appendix-h'}.get(name, test)
    js = 'assets/' + asset + '.js'
    browser = folder/'final-browser.json'
    if not browser.is_file():
        browser = folder/'browser.json'
    test_file = 'tests/generated.py' if name == 'ch19' else f'tests/{test}.py'
    files = [unit['source'], test_file]
    if (root/js).is_file():
        files.append(js)
    inputs = {key:digest(root/key) for key in files}
    unit['input_hashes'] = inputs
    unit['dependency_hashes'] = {dependency:digest(root / units[dependency]['source'])
                                 for dependency in unit['dependencies']}
    reviewed = (folder/'statements.json').is_file() and (
        json.loads((folder/'statements.json').read_text())['sha256'] == inputs[unit['source']])
    dimensions = dict(manuscript='review_recorded' if reviewed else 'in_progress',
                      pedagogy='review_recorded' if reviewed and (folder/'REVIEW.md').is_file() else 'in_progress',
                      adversarial='review_recorded' if reviewed and (folder/'ADVERSARIAL.md').is_file() else 'in_progress',
                      technical=status(browser,inputs),
                      figures=status(folder/'final-expanded-math.json',inputs),
                      external_mapping='blocked')
    unit['dimensions'].update(dimensions)
    unit['blockers'] = [f'{k}: {v}' for k,v in dimensions.items() if v != 'passed' and k != 'external_mapping']
    unit['blockers'].append('External source copies were unavailable for fresh inspection offline.')
    unit['evidence'] = [dict(path=str(p.relative_to(root)),sha256=digest(p))
                        for p in sorted(folder.iterdir()) if p.is_file() and
                        p.suffix in {'.json','.md','.log','.png'}]
    print(name, dimensions)
tmp = progress.with_suffix('.tmp')
tmp.write_text(json.dumps(data,indent=2)+'\n')
tmp.replace(progress)
