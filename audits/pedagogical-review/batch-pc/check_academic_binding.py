"""Reconcile historical evidence and confirm that numbered results retain their exact content."""
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

from bs4 import BeautifulSoup

repo, stage, output = (Path(arg) for arg in sys.argv[1:])
base = 'b8dc79543c06f960834dd3203c77397d6f0b418d'

def at(path):
    return subprocess.check_output(['git', '-C', str(repo), 'show', f'{base}:{path}'])

def sha(data):
    return sha256(data).hexdigest()

def read_commit(path):
    return json.loads(at(path))

pedagogical = Path('audits/pedagogical-review')
pb = read_commit(pedagogical / 'batch-pb/evidence-hashes.json')['sha256']
for path, expected in pb.items():
    assert sha(at(path)) == expected, path

global_root = Path('audits/global-review')
batch_c = read_commit(global_root / 'batch-c/evidence-hashes.json')['sha256']
verified_prior = {}
for path, expected in batch_c.items():
    if path.startswith('batch-c/'):
        assert sha(at(global_root / path)) == expected, path
        verified_prior[str(global_root / path)] = expected

initial = read_commit(global_root / 'batch-c/source-bindings.json')['test_inputs_sha256']

def closed_text(source):
    soup = BeautifulSoup(source, 'html.parser')
    entries = []
    for heading in soup.find_all('h3'):
        if re.match(r'^(?:(?:Definition|Theorem|Proposition|Corollary|Lemma)\s+\d+\.\d+)', heading.get_text(strip=True)):
            entries.append(heading.parent.get_text(' ', strip=True))
    entries += [detail.get_text(' ', strip=True) for detail in soup.select('details')
                if detail.summary and detail.summary.get_text(strip=True).startswith('Proof')]
    return entries

chapters = []
for n in range(21, 31):
    path = f'src/chapters/{n:02}.html'
    before = at(path)
    after = (stage / path).read_bytes()
    assert sha(before) == initial[path], path
    assert closed_text(before) and closed_text(before) == closed_text(after), path
    assert (repo / path).read_bytes() == after, path
    assert re.findall(rb'\\tag\{[^}]+\}', before) == re.findall(rb'\\tag\{[^}]+\}', after), path
    chapters.append(dict(path=path, prior_sha256=sha(before), current_sha256=sha(after),
                         unchanged_numbered_and_proof_entries=len(closed_text(after))))

output.write_text(json.dumps(dict(baseline=base, pb_evidence_count=len(pb), global_batch_c_evidence=verified_prior, chapters=chapters),
                             indent=2) + '\n')
print(f'Batch P-B: {len(pb)} evidence hashes verified')
print(f'Global Batch C: {len(verified_prior)} evidence hashes and {len(chapters)} manuscript hashes')
print(f'Unchanged numbered and proof entries: {sum(row["unchanged_numbered_and_proof_entries"] for row in chapters)}')
