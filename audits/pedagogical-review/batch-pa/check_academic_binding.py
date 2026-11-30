"""Reconcile historical evidence and confirm that numbered results retain their exact content."""
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

from bs4 import BeautifulSoup

repo, stage, output = (Path(arg) for arg in sys.argv[1:])
base = 'fc39ad6a841662de7a4f4fe841af5e0ed06ef726'

def at(commit, path):
    return subprocess.check_output(['git', '-C', str(repo), 'show', f'{commit}:{path}'])

def sha(data):
    return sha256(data).hexdigest()

def read_commit(path):
    return json.loads(at(base, path))

global_root = Path('audits/global-review')
batch_d = read_commit(global_root / 'batch-d/evidence-hashes.json')['sha256']
for path, expected in batch_d.items():
    assert sha(at(base, global_root / path)) == expected, path

batch_a = read_commit(global_root / 'batch-a/evidence-hashes.json')['sha256']
verified_prior = {}
for path, expected in batch_a.items():
    if not path.startswith('batch-a/'):
        continue
    assert sha(at(base, global_root / path)) == expected, path
    verified_prior[str(global_root / path)] = expected

matrix = read_commit(global_root / 'coverage.json')
for row in matrix['units']:
    assert sha(at(base, row['source'])) == row['source_sha256'], row['source']

initial = read_commit(global_root / 'batch-a/source-bindings.json')['test_inputs_sha256']

def closed_text(source):
    soup = BeautifulSoup(source, 'html.parser')
    entries = []
    for heading in soup.find_all('h3'):
        if re.match(r'^(Definition|Theorem|Proposition|Corollary|Lemma)\s+\d+\.', heading.get_text(strip=True)):
            entries.append(heading.parent.get_text(' ', strip=True))
    return entries

chapters = []
for n in range(1, 11):
    path = f'src/chapters/{n:02}.html'
    before = at(base, path)
    after = (stage / path).read_bytes()
    assert sha(before) == initial[path], path
    assert closed_text(before) and closed_text(before) == closed_text(after), path
    assert (repo / path).read_bytes() == after, path
    assert re.findall(rb'\\tag\{[^}]+\}', before) == re.findall(rb'\\tag\{[^}]+\}', after), path
    chapters.append(dict(path=path, prior_sha256=sha(before), current_sha256=sha(after),
                         unchanged_numbered_results=len(closed_text(after))))

output.write_text(json.dumps(dict(baseline=base, batch_d_evidence_count=len(batch_d),
                                  original_coverage_source_count=len(matrix['units']),
                                  batch_a_evidence=verified_prior, chapters=chapters),
                             indent=2) + '\n')
print(f'Batch D: {len(batch_d)} evidence hashes; global matrix: {len(matrix["units"])} manuscript hashes')
print(f'Batch A: {len(verified_prior)} evidence hashes and {len(chapters)} manuscript hashes')
print(f'Unchanged numbered results: {sum(row["unchanged_numbered_results"] for row in chapters)}')
