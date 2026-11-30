"""Match incoming evidence and verify preservation of formal source text."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlsplit

from bs4 import BeautifulSoup

repo, stage, output = map(Path, sys.argv[1:])
baseline = '26e09ca893d576e4b28886afb59e2a3f6f3cf882'
global_d = 'fc39ad6a841662de7a4f4fe841af5e0ed06ef726'
ped = Path('audits/pedagogical-review')
academic = Path('audits/global-review')

def at(commit, path):
    return subprocess.check_output(['git', '-C', str(repo), 'show', f'{commit}:{path}'])

def digest(data):
    return sha256(data).hexdigest()

def formal(soup):
    return [tag.get_text(' ', strip=True) for tag in
            soup.select('.definition, .theorem, .example, .remark, details:has(> summary)')]

def hrefs(soup):
    return [(el['href'], el.get_text(' ', strip=True)) for el in soup.select('dl a[href]')]

pc = json.loads(at(baseline, ped / 'batch-pc/evidence-hashes.json'))['sha256']
for path, expected in pc.items():
    assert digest(at(baseline, path)) == expected, path
batch_d = json.loads(at(global_d, academic / 'batch-d/evidence-hashes.json'))['sha256']
for path, expected in batch_d.items():
    assert digest(at(global_d, academic / path)) == expected, path
inputs = json.loads(at(global_d, academic / 'batch-d/source-bindings.json'))['test_inputs_sha256']
rows = []
for unit in 'abcdefgh':
    path = Path(f'src/appendices/{unit}.html')
    before, after = at(baseline, path), (stage / path).read_bytes()
    assert digest(before) == inputs[str(path)]
    assert after == (repo / path).read_bytes()
    old, new = [BeautifulSoup(source, 'html.parser') for source in (before, after)]
    assert formal(old) == formal(new), path
    if unit == 'g':
        assert len(hrefs(old)) == 40 and hrefs(old) == hrefs(new)
        local = new.select('#registry-scope a[href^="#"]')
        assert len(local) == 4
        assert all(new.find(id=urlsplit(link['href']).fragment) for link in local)
    rows.append(dict(path=str(path), incoming_sha256=digest(before), revised_sha256=digest(after),
                     unchanged_formal_and_disclosure_entries=len(formal(new))))
output.write_text(json.dumps(dict(pedagogical_commit=baseline, global_d_commit=global_d,
                                  pc_evidence=pc, global_d_evidence=batch_d, appendices=rows), indent=2) + '\n')
print(f'{len(pc)} P-C artifacts and {len(batch_d)} Global D artifacts bound to their commits.')
print(f'All eight incoming manuscripts match. Preserved {sum(x["unchanged_formal_and_disclosure_entries"] for x in rows)} formal and disclosure entries.')
print('All 40 registry entries preserved. Four new local navigation links resolved.')
