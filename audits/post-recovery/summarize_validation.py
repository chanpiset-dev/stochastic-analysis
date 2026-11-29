"""Verify current evidence files and index their scope against the tested sources."""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEST = Path(__file__).resolve().parent
SCOPE = {
    'development': 'Unchanged development gate in Linux/loopback Chromium. Hosted CI and device validation are separate.',
    'integration': 'Unchanged integration probe. Ledger prerequisites stop execution before integrated deployment checks.',
    'reader': 'Actual routed reader, all 38 units at 768 px. An optional favicon 404 is recorded separately.',
    'reader-initial': 'Intermediate browser run before the final visibility filter and source edits. Superseded.',
    'cross-references': 'Unchanged static link, equation, and inventory check against generated pages.',
    'figure20': 'Routed expanded proof, overflow and reload defaults at four widths, with PNG captures.',
    'figure23': 'Routed expanded proof, overflow and reload defaults at four widths, with PNG captures.',
    'figure24-26': 'Initial optional check lacked SciPy in this Python. Superseded by the installed SciPy runtime.',
    'figure24-26-scipy': 'Four-width numeric comparisons, controls and quadrature on auxiliary figures. SciPy 1.17.0.',
    'figure-layout': 'All routed figure/lab and control bounding boxes at four widths. No quantitative or interaction proof.',
}


def digest(file):
    return sha256(file.read_bytes()).hexdigest()


summary = {}
for name, limitation in SCOPE.items():
    path = DEST / (name + '.json')
    if not path.exists():
        summary[name] = dict(state='unfinalized', scope=limitation)
        continue
    record = json.loads(path.read_text())
    log = path.with_suffix('.log')
    if 'log_sha256' in record:
        assert digest(log) == record['log_sha256'], name
        assert sha256(json.dumps(record['inputs'], sort_keys=True).encode()).hexdigest() == record['input_fingerprint_sha256']
    input_differences = {}
    for filename, fingerprint in record['inputs'].items():
        file = ROOT / filename
        if not file.exists() or digest(file) != fingerprint:
            input_differences[filename] = fingerprint
    candidate = dict(state='executed', command=record['command'], exit_code=record['exit_code'],
                     tested_fingerprint=record.get('input_fingerprint_sha256'), current_input_differences=input_differences,
                     log=log.name, metadata=path.name, log_sha256=digest(log), scope=limitation)
    if name == 'figure-layout':
        candidate['supplemental_test_script_sha256'] = digest(DEST / 'verify_figure_layout.py')
        candidate['supplemental_hash_context'] = 'The added test script was saved before invocation and was hashed on readback.'
    summary[name] = candidate

# Aggregate technical source hashes independent of audit-only metadata changes.
snapshot = json.loads((DEST / 'source-inventory.json').read_text())
site_input_paths = [p for p in sorted(snapshot['files']) if p.startswith(('src/', 'assets/')) or p == 'build.py']
site_fingerprint = sha256(json.dumps({p: digest(ROOT/p) for p in site_input_paths}, sort_keys=True).encode()).hexdigest()

artifact_paths = sorted((DEST / 'current-test-outputs').rglob('*'))
artifact_hashes = {str(p.relative_to(DEST)): digest(p) for p in artifact_paths if p.is_file()}
for name in ('reader-results.json', 'figure-layout-results.json'):
    artifact_hashes[name] = digest(DEST / name)
data = dict(technical_source_fingerprint_sha256=site_fingerprint, tests=summary,
            result_artifact_sha256=artifact_hashes)
(DEST / 'validation-summary.json').write_text(json.dumps(data, indent=2)+'\n')
print('Source fingerprint', site_fingerprint)
for name, result in summary.items():
    print(name, result.get('exit_code', result['state']))
