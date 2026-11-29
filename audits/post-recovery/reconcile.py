"""Inventory the recovered sources and classify recorded evidence without certifying proofs."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
DEST = Path(__file__).resolve().parent
BASE = '4d8143660d3f307ea34c8c6f42cd1c2520cb5918'
RECOVERED = '5423a868126997318c11ec37986a24f047892060'
AUDIT = ROOT / 'audits/academic-autonomous'
LEGACY_HEAT = re.compile(r'^(19\.\d+)(?:–(19\.\d+))?\s*·')
FORMAL = re.compile(r'^(Definition|Theorem|Proposition|Lemma|Corollary|Example|Remark)\s+(\w+\.\d+)')
progress = json.loads((ROOT / 'academic-audit/ACADEMIC_PROGRESS.json').read_text())
manifest = json.loads((ROOT / 'src/manifest.json').read_text())


def digest(content):
    return sha256(content).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args])


def write(filename, data):
    (DEST / filename).write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')


protected = {}
for filename, expected in progress['protected_hashes'].items():
    current = digest((ROOT / filename).read_bytes())
    assert expected == current, filename
    protected[filename] = current
for directory in ('scripts', 'tasks', '.github', 'tests'):
    for filename in git('ls-tree', '-r', '--name-only', BASE, '--', directory).decode().splitlines():
        assert digest(git('show', f'{BASE}:{filename}')) == digest((ROOT / filename).read_bytes()), filename
assert git('show', f'{BASE}:QUALITY_GATES.md') == (ROOT / 'QUALITY_GATES.md').read_bytes()

files = {}
for filename in git('ls-tree', '-r', '--name-only', RECOVERED, '--', 'src', 'assets', 'tests',
                    'tasks', 'scripts', '.github', 'build.py', 'QUALITY_GATES.md').decode().splitlines():
    path = ROOT / filename
    recovered = digest(git('show', f'{RECOVERED}:{filename}'))
    files[filename] = dict(recovered=recovered, current=digest(path.read_bytes()), bytes=path.stat().st_size)

def cites_result(line, result_id):
    if re.search(rf'(?<![\w.]){re.escape(result_id)}(?!\d)', line):
        return True
    prefix, number = result_id.split('.')
    for first, last in re.findall(rf'(?<![\w.]){prefix}\.(\d+)–{prefix}\.(\d+)(?!\d)', line):
        if int(first) <= int(number) <= int(last):
            return True
    return False


def current_review_name(code):
    if code.startswith('app'):
        return ('verification-ch19-appF-appH.md' if code in {'appF', 'appH'}
                else 'adversarial-appA-appE-appG.md')
    chapter = int(code[2:])
    for maximum, name in [
        (3, 'verification-ch01-ch03.md'), (11, 'adversarial-ch04-ch11.md'),
        (18, 'adversarial-ch12-ch18.md'), (19, 'verification-ch19-appF-appH.md'),
        (24, 'adversarial-ch20-ch24-ch26.md'), (25, 'adversarial-ch25.md'),
        (26, 'adversarial-ch20-ch24-ch26.md'), (30, 'adversarial-ch27-ch30.md'),
    ]:
        if chapter <= maximum:
            return name
    raise ValueError(code)


coverage = []
figures = []
unit_inventory = []
logs = []
for unit in progress['units']:
    code, filename = unit['id'], unit['source']
    path = ROOT / filename
    source_hash = files[filename]['current']
    recovered_hash = files[filename]['recovered']
    records = AUDIT / code
    inventory = json.loads((records / 'statements.json').read_text())
    review = (records / 'REVIEW.md').read_text()
    adversarial = (records / 'ADVERSARIAL.md').read_text()
    html = BeautifulSoup(path.read_text(), 'html.parser')
    review_file = DEST / current_review_name(code)
    review_text = review_file.read_text()
    assert source_hash in review_text, (code, review_file.name)
    statements = []
    for heading in html.find_all(['h2', 'h3', 'h4', 'strong']):
        label = heading.get_text(' ', strip=True)
        formal = FORMAL.match(label)
        heat = LEGACY_HEAT.match(label) if code == 'ch19' else None
        if formal:
            result_ids = [formal.group(2)]
        elif heat:
            result_ids = [i for i in heat.groups() if i]
        else:
            continue
        for result_id in result_ids:
            anchor = heading.get('id') or heading.parent.get('id') or ''
            listed = any((anchor and row.get('locator') == anchor) or re.search(rf'(?<![\w.]){re.escape(result_id)}(?!\d)', row.get('locator') or '')
                         for row in inventory['statements'])
            review_lines = [i for i, line in enumerate(review_text.splitlines(), 1)
                            if cites_result(line, result_id)]
            statements.append(dict(id=result_id, title=label, line=heading.sourceline, inventoried=listed,
                review_references=review_lines,
                review_scope=('candidate citation; verify context and rubric' if review_lines
                              else 'consult grouped or historical source review; per-result mapping pending')))
    audit_hashes = [digest((records / name).read_bytes()) for name in ('statements.json', 'REVIEW.md', 'ADVERSARIAL.md')]
    coverage.append(dict(unit=code, source=filename, sha256=source_hash, recovered_sha256=recovered_hash,
        recovered_progress_matches=unit.get('recovered_source_sha256') == recovered_hash,
        inventory_sha256_matches_recovered=inventory['sha256'] == recovered_hash,
        inventory_sha256_matches_current=inventory['sha256'] == source_hash,
        current_review=str(review_file.relative_to(ROOT)), current_review_sha256=digest(review_file.read_bytes()),
        current_review_revision_matches=True,
        review_mentions=len(re.findall(r'\b[A-H0-9]+\.\d+\b', review)),
        adversarial_reviewer_hashes=re.findall(r'[a-f0-9]{64}', adversarial),
        record_hashes=dict(zip(('inventory', 'first_pass', 'adversarial'), audit_hashes)),
        inventory_entries=len(inventory['statements']), statements=statements,
        recovered_dimensions=unit['dimensions'], proof_certification='not established by inventory or status'))
    src_figures = [dict(id=f.get('id') or f.get('data-lab'), line=f.sourceline,
                   caption=(f.find('figcaption').get_text(' ', strip=True) if f.find('figcaption') else None),
                   controls=[dict(id=x.get('id'), type=x.get('type', x.name), min=x.get('min'),
                                  max=x.get('max'), step=x.get('step'), value=x.get('value'))
                             for x in f.select('input,select,button')]) for f in html.select('figure, [data-lab]')]
    js_files = sorted({Path(tag['src']).name for tag in html.select('script[src]')})
    unit_inventory.append(dict(unit=code, source=filename, source_sha256=source_hash,
          sections=[n.get('id') for n in html.select('section')], figures=len(src_figures), scripts=js_files))
    figures.append(dict(unit=code, source_sha256=source_hash, figures=src_figures,
        scripts={n: files.get(f'assets/{n}') for n in js_files},
        unchanged_test=('tests/generated.py' if code == 'ch19' else
                        f'tests/chapter{code[2:]}.py' if code.startswith('ch') else f'tests/appendix{code[-1]}.py'),
        recovered_adversarial_summary=adversarial.split('\n\n')[1]))

for record in sorted(AUDIT.rglob('*.json')):
    item = json.loads(record.read_text())
    if not isinstance(item, dict) or 'exit_code' not in item:
        continue
    inputs = item.get('inputs', {})
    missing = [f for f in inputs if not (ROOT / f).is_file()]
    changed = [f for f, expected in inputs.items() if (ROOT / f).is_file() and
               digest((ROOT / f).read_bytes()) != expected]
    log = record.with_suffix('.log')
    logs.append(dict(record=str(record.relative_to(ROOT)), exit_code=item['exit_code'],
        timeout=item.get('timed_out'), command=item.get('command'), recorded_environment=item.get('environment'),
        log_exists=log.is_file(), log_sha256=digest(log.read_bytes()) if log.is_file() else None,
        input_count=len(inputs), missing_inputs=missing, mismatched_inputs=changed,
        shared_reader_fingerprinted='assets/reader.js' in inputs,
        shared_style_fingerprinted='assets/style.css' in inputs))

tasks = json.loads((ROOT / 'tasks/textbook.json').read_text())['tasks']
status = {task['id']: task['status'] for task in tasks}
required = {
    'manuscript': 'Current source fingerprint and complete original proofs, examples, assumptions, dependencies and exact source crosswalk (G1).',
    'review': 'Source-bound per-result hypothesis, prerequisite, proof and edge-case findings, separate adversarial dispositions and verified exact-source mappings (G2).',
    'implement': 'Reviewed manuscript and figures in the approved templates; stable anchors, accessibility, navigation and source/build comparison (G3).',
    'validate': 'Current-source unchanged unit/browser/numerical logs with commands and exit codes, figure controls and responsive results (G4).',
    'preview': 'Dependency coverage, part academic audit, observable hosted CI and preview SHA, plus release checks (G5).',
}
blockers = []
for task in tasks:
    if task['status'] == 'complete' or task['id'] in {'integrated-preview', 'final-preview', 'author-review'}:
        continue
    t = dict(task)
    t['incomplete_dependencies'] = [d for d in t['depends'] if status[d] != 'complete']
    role = t['id'].rsplit('-', 1)[-1]
    t['evidence_needed'] = required.get(role, 'All part and appendix validations plus global dependencies, notation, '
        'accessibility, bibliography, source-mapping and full regression evidence (G1–G5).')
    blockers.append(t)

assert len(manifest['chapters']) == 30 and len(manifest['appendices']) == 8
assert len(coverage) == 38 and len({r['source'] for r in coverage}) == 38
inventory = dict(original_baseline=BASE, recovered_commit=RECOVERED,
    protected=protected, source_ledger_original=digest(git('show', f'{BASE}:SOURCE_LEDGER.md')),
    source_ledger_recovered=digest(git('show', f'{RECOVERED}:SOURCE_LEDGER.md')),
    source_ledger_current=digest((ROOT / 'SOURCE_LEDGER.md').read_bytes()),
    files=files, units=unit_inventory)
write('source-inventory.json', inventory)
write('review-coverage.json', coverage)
write('figure-inventory.json', figures)
write('historical-validation.json', logs)
write('integration-blockers.json', blockers)
print('Units:', len(coverage), 'Numbered result candidates:', sum(len(r['statements']) for r in coverage),
      'Historical validation records:', len(logs), 'Integration blockers:', len(blockers))
print('Blocker categories:', dict(Counter(x['id'].rsplit('-', 1)[-1] for x in blockers)))
