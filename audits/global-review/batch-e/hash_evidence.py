"""Write or independently check the Global Batch E evidence manifest."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true')
args = parser.parse_args()

batch = Path('audits/global-review/batch-e')
manifest = batch / 'evidence-hashes.json'
paths = [path for path in batch.rglob('*') if path.is_file() and path != manifest]
paths.extend(map(Path, (
    'SOURCE_LEDGER.md',
    'audits/global-review/RESUME.md',
    'audits/pedagogical-review/RESUME.md',
)))
actual = {str(path): sha256(path.read_bytes()).hexdigest() for path in sorted(paths)}
if args.check:
    if actual != json.loads(manifest.read_text()):
        parser.exit(1, 'Evidence hashes or inventory differ from the manifest.\n')
else:
    manifest.write_text(json.dumps(actual, indent=2) + '\n')
print(f'{len(actual)} evidence hashes {"verified" if args.check else "recorded"}.')
