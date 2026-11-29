"""Record an unchanged validation command and its raw output."""
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
import signal
from pathlib import Path
import subprocess
import sys

folder, timeout, *command = sys.argv[1:]
root = Path(__file__).resolve().parents[1]
folder = root / folder
folder.parent.mkdir(parents=True, exist_ok=True)
files = set()
for location in ('src', 'assets', 'tests', 'tasks', 'scripts', 'academic-audit'):
    files.update(p for p in (root / location).rglob('*')
                 if p.is_file() and '__pycache__' not in p.parts and p.suffix not in {'.json', '.pyc'})
files.update([root / 'src/manifest.json', *sorted((root / 'tasks').glob('*.json'))])
inputs = {str(p.relative_to(root)): sha256(p.read_bytes()).hexdigest() for p in sorted(files)}
started = datetime.now(timezone.utc).isoformat()
timed_out = False
with folder.with_suffix('.log').open('wb') as log:
    try:
        with subprocess.Popen(
            command, cwd=root, stdout=log, stderr=subprocess.STDOUT, start_new_session=True,
        ) as process:
            try:
                exit_code = process.wait(timeout=int(timeout))
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait()
                exit_code, timed_out = 124, True
    except OSError as error:
        log.write(str(error).encode())
        exit_code = 127
meta = dict(command=command, cwd=str(root), started_utc=started,
            ended_utc=datetime.now(timezone.utc).isoformat(), exit_code=exit_code,
            timeout_seconds=int(timeout), timed_out=timed_out, python=sys.version,
            inputs=inputs)
folder.with_suffix('.json').write_text(json.dumps(meta, indent=2) + '\n')
print(f'{exit_code}  {" ".join(command)}')
sys.exit(exit_code)
