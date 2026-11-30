"""Reconcile historical evidence and confirm that numbered results retain their exact content."""
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

from bs4 import BeautifulSoup

repo, stage, output = (Path(arg) for arg in sys.argv[1:])
base = 'ecdbffd7fc50d09ae0b0784b05643bea3948d5a0'

def at(path):
    return subprocess.check_output(['git', '-C', str(repo), 'show', f'{base}:{path}'])

def sha(data):
    return sha256(data).hexdigest()

def read_commit(path):
    return json.loads(at(path))

pedagogical = Path('audits/pedagogical-review')
pa = read_commit(pedagogical / 'batch-pa/evidence-hashes.json')['sha256']
for path, expected in pa.items():
    assert sha(at(path)) == expected, path

global_root = Path('audits/global-review')
batch_b = read_commit(global_root / 'batch-b/evidence-hashes.json')['sha256']
verified_prior = {}
for path, expected in batch_b.items():
    if path.startswith('batch-b/'):
        assert sha(at(global_root / path)) == expected, path
        verified_prior[str(global_root / path)] = expected

initial = read_commit(global_root / 'batch-b/source-bindings.json')['test_inputs_sha256']

def closed_text(source):
    soup = BeautifulSoup(source, 'html.parser')
    entries = []
    for heading in soup.find_all('h3'):
        if re.match(r'^(?:(?:Definition|Theorem|Proposition|Corollary|Lemma)\s+\d+\.\d+|19\.\d+(?:–19\.\d+)?\s+·)', heading.get_text(strip=True)):
            entries.append(heading.parent.get_text(' ', strip=True))
    return entries

chapters = []
for n in range(11, 21):
    path = f'src/chapters/{n:02}.html'
    before = at(path)
    after = (stage / path).read_bytes()
    assert sha(before) == initial[path], path
    assert closed_text(before) and closed_text(before) == closed_text(after), path
    assert (repo / path).read_bytes() == after, path
    assert re.findall(rb'\\tag\{[^}]+\}', before) == re.findall(rb'\\tag\{[^}]+\}', after), path
    chapters.append(dict(path=path, prior_sha256=sha(before), current_sha256=sha(after),
                         unchanged_numbered_results=len(closed_text(after))))

output.write_text(json.dumps(dict(baseline=base, pa_evidence_count=len(pa), global_batch_b_evidence=verified_prior, chapters=chapters),
                             indent=2) + '\n')
print(f'Batch P-A: {len(pa)} evidence hashes verified')
print(f'Global Batch B: {len(verified_prior)} evidence hashes and {len(chapters)} manuscript hashes')
print(f'Unchanged numbered results: {sum(row["unchanged_numbered_results"] for row in chapters)}')
