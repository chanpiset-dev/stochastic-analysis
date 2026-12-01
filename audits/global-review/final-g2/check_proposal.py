"""Check the proposed G2 closure against the current official ledger without writing it."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise SystemExit(message)


proposal = json.loads(Path('audits/global-review/final-g2/ledger-proposal.json').read_text())
guards = proposal['preconditions']
require(proposal['status'] == 'proposed; unapplied' and guards['requires_separate_approval'],
        'Proposal must require explicit approval.')
branch = subprocess.check_output(['git', 'branch', '--show-current'], text=True).strip()
require(branch == proposal['branch'], 'Recovery branch guard differs.')
require(subprocess.run(
    ['git', 'merge-base', '--is-ancestor', guards['base_acceptance_commit'], 'HEAD'],
    check=False,
).returncode == 0, 'Recovery history guard differs.')

ledger = Path(guards['path'])
require(digest(ledger) == guards['sha256'], 'Official ledger hash differs.')
tasks = {entry['id']: entry for entry in json.loads(ledger.read_text())['tasks']}
task = tasks[guards['task']]
require(task['status'] == guards['current_status']
        and task.get('evidence') == guards['current_evidence'], 'Task guard differs.')
expected = guards['prerequisites_in_ledger_order']
require(len(expected) == 14 and task['depends'] == [item['id'] for item in expected],
        'Prerequisite order differs.')
for item in expected:
    recorded = tasks[item['id']]
    require(recorded['status'] == item['status'] == 'complete'
            and sha256(recorded['evidence'].encode()).hexdigest() == item['evidence_sha256'],
            f'Prerequisite evidence differs for {item["id"]}.')

source = proposal['tested_source']
require(digest('SOURCE_LEDGER.md') == source['source_ledger_sha256'], 'Source ledger hash differs.')
require(digest('QUALITY_GATES.md') == source['quality_gates_sha256'], 'Quality gate hash differs.')
for name, expected in proposal['evidence_sha256'].items():
    require(digest(name) == expected, f'Evidence hash differs for {name}.')
bindings = json.loads(Path(source['tested_input_manifest']).read_text())
for name, expected in bindings['tested_input_hashes'].items():
    require(digest(name) == expected, f'Tested input hash differs for {name}.')

require(tasks['final-preview']['depends'] == ['global-review']
        and tasks['final-preview']['status'] == 'pending', 'Final preview guard differs.')
require(proposal['proposed_change']['id'] == 'global-review'
        and proposal['proposed_change']['status'] == 'complete',
        'Proposed transition differs.')
print(f'14 prerequisite records, {len(bindings["tested_input_hashes"])} tested inputs, '
      f'and {len(proposal["evidence_sha256"])} proposal evidence hashes verified.')
print('The proposal is unapplied and the ledger remains pending.')
