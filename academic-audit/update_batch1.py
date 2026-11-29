"""Reconcile first-batch evidence without upgrading missing or mismatched tests."""
from hashlib import sha256
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
audit = root / 'audits/academic-autonomous'
progress = root / 'academic-audit/ACADEMIC_PROGRESS.json'
data = json.loads(progress.read_text())
units = {u['id']: u for u in data['units']}
digest = lambda file: sha256(file.read_bytes()).hexdigest()
scoped = {
    'appA': ('appendix-a', 'appendixA', 'final-browser', 'supplemental'),
    'appB': ('appendix-b', 'appendixB', 'unchanged-browser', 'final-expanded-figures'),
    'ch03': ('chapter03', 'chapter03', 'final-browser', 'final-expanded-figures'),
    'ch04': ('chapter04', 'chapter04', 'unchanged-browser', 'final-expanded-figures'),
    'ch05': ('chapter05', 'chapter05', 'final-browser', 'final-expanded-math'),
    'ch06': ('chapter06', 'chapter06', 'final-browser', 'final-expanded-math'),
}
def result(path, inputs):
    if not path.is_file():
        return 'in_progress'
    report = json.loads(path.read_text())
    if report['exit_code'] != 0:
        return 'blocked'
    if any(report['inputs'].get(k) != v for k, v in inputs.items()):
        return 'stale'
    return 'passed'

for name, (asset, test, browser, figures) in scoped.items():
    unit = units[name]
    folder = audit / name
    js = f'assets/{asset}.js'
    test_file = f'tests/{test}.py'
    inputs = {key: digest(root/key) for key in (unit['source'], js, test_file)}
    unit['input_hashes'] = inputs
    unit['dependency_hashes'] = {dependency: digest(root / units[dependency]['source'])
                                 for dependency in unit['dependencies']}
    verified = (folder/'statements.json').is_file() and (
        json.loads((folder/'statements.json').read_text())['sha256'] == inputs[unit['source']])
    unit['dimensions'].update(
        manuscript='review_recorded' if verified else 'stale',
        pedagogy='review_recorded' if verified and (folder/'REVIEW.md').is_file() else 'stale',
        adversarial='review_recorded' if verified and (folder/'ADVERSARIAL.md').is_file() else 'stale',
        technical=result(folder/f'{browser}.json', inputs),
        figures=result(folder/f'{figures}.json', {k: v for k,v in inputs.items() if k != test_file}),
        external_mapping='blocked',
    )
    unit['blockers'] = ['Exact external source copies are absent from the offline workspace. Historical mappings retained.']
    if unit['dimensions']['technical'] != 'passed':
        unit['blockers'].append(f'Current-source {test_file} evidence is {unit["dimensions"]["technical"]}.')
    if unit['dimensions']['figures'] != 'passed':
        unit['blockers'].append(f'Current-source four-width expanded-math and figure evidence is {unit["dimensions"]["figures"]}.')
    unit['evidence'] = [dict(path=str(p.relative_to(root)),sha256=digest(p))
                        for p in sorted(folder.iterdir())
                        if p.is_file() and p.suffix in {'.json','.md','.log','.png'}]
folder = audit/'batch1-development'
data['batch1_gate_evidence'] = [
    dict(path=str(p.relative_to(root)), sha256=digest(p), exit_code=json.loads(p.read_text())['exit_code'])
    for p in sorted(folder.glob('*.json'))
    if 'exit_code' in json.loads(p.read_text())]
data['planned_resume'] = ['Complete any remaining Batch 1 current-source checks identified in unit blockers.',
                          'Chapter 7 is the next new manuscript unit, followed by Chapters 8–11. Appendix F depends on Chapter 13 and follows that prerequisite.',
                          'Review the remaining Pass 2A dimensions in Chapters 1 and 2, then run final regression after all manuscript batches.']
tmp = progress.with_suffix('.tmp')
tmp.write_text(json.dumps(data,indent=2)+'\n')
tmp.replace(progress)
print('\n'.join(f'{name}: {units[name]["dimensions"]}' for name in scoped))
