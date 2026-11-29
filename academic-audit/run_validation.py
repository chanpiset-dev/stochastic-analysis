"""Record an unchanged validation command and its raw output."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from importlib.metadata import PackageNotFoundError, version
import os
import platform
import shutil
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
files.update([root / 'build.py', root / 'QUALITY_GATES.md', root / 'src/manifest.json',
              *sorted((root / 'tasks').glob('*.json'))])
inputs = {str(p.relative_to(root)): sha256(p.read_bytes()).hexdigest() for p in sorted(files)}
def tool_version(executable):
    if not shutil.which(executable):
        return None
    return subprocess.run([executable, '--version'], capture_output=True, text=True).stdout.strip()

def package_version(package):
    try:
        return version(package)
    except PackageNotFoundError:
        return None

environment = dict(platform=platform.platform(), python_executable=sys.executable,
                   python=sys.version, node=tool_version('node'), chromium=tool_version('chromium'),
                   playwright=package_version('playwright'), beautifulsoup4=package_version('beautifulsoup4'))
fingerprint = sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()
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
            environment=environment, input_fingerprint_sha256=fingerprint, inputs=inputs,
            log_sha256=sha256(folder.with_suffix('.log').read_bytes()).hexdigest())
folder.with_suffix('.json').write_text(json.dumps(meta, indent=2) + '\n')
print(f'{exit_code}  {" ".join(command)}')
sys.exit(exit_code)
