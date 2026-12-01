"""Verify the evidence for the incoming Batch E source revision."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess

baseline = '69b493ba30a9c6d6502ae82ebd2e2dd560810ee5'
batch = Path('audits/global-review/batch-e')
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--build', type=Path, help='Existing, isolated Batch E test tree')
options = parser.parse_args()


def digest(data):
    return sha256(data).hexdigest()


def verify(entries, root=Path('.'), at_baseline=False):
    for filename, expected in entries.items():
        if at_baseline:
            data = subprocess.check_output(['git', 'show', f'{baseline}:{filename}'])
        else:
            data = (root / filename).read_bytes()
        if digest(data) != expected:
            raise SystemExit(f'SHA-256 mismatch for {filename}')
    return len(entries)


manifest = json.loads((batch / 'evidence-hashes.json').read_text())
bindings = json.loads((batch / 'source-bindings.json').read_text())
print(f'Incoming evidence hashes: {verify(manifest, at_baseline=True)}')
print(f'Tested inputs in current tree: {verify(bindings["tested_input_hashes"])}')
print(f'Reference-only inputs in current tree: {verify(bindings["reference_only_hashes"])}')
retained_evidence = {path: sha for path, sha in manifest.items()
                     if path != 'audits/global-review/RESUME.md'}
print(f'Unchanged evidence in current tree: {verify(retained_evidence)}')
if options.build:
    print(f'Existing generated-reader hashes: {verify(bindings["built_unit_hashes"], options.build)}')

gate = (batch / 'development.log').read_text().splitlines()
assert gate[-1] == 'Exit code: 0'
assert '31/31 checks passed' in gate
assert len(json.loads((batch / 'all-chapters-results.json').read_text())) == 152
assert len(json.loads((batch / 'playback.json').read_text())) == 84
assert (batch / 'pe-generated-timeout.log').read_bytes() == Path(
    'audits/pedagogical-review/batch-pe/generated-initial.log').read_bytes()
ledger = json.loads(Path('tasks/textbook.json').read_text())['tasks']
tasks = {task['id']: task for task in ledger}
task = tasks['global-review']
assert task['status'] == 'pending'
assert len(task['depends']) == 14
assert all(tasks[dep]['status'] == 'complete' for dep in task['depends'])
assert tasks['final-preview']['depends'] == ['global-review']
print(f'Official ledger SHA-256: {digest(Path("tasks/textbook.json").read_bytes())}')
print('Verified inherited gate exit 0, 31 numerical checks, 152 browser cases, 84 playback cases.')
print('Original Chapter 19 timeout log matches byte for byte.')
print('global-review is pending with 14 completed dependencies. Its direct successor is final-preview.')
