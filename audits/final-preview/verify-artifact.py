"""Compare the Actions Pages ZIP to the reviewed build without extracting archive paths."""

from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
import tarfile
from zipfile import ZipFile

directory = Path(__file__).resolve().parent
archive, manifest = map(Path, sys.argv[1:3])
expected = json.loads((directory / 'local-build.json').read_text())
metadata = json.loads(manifest.read_text())
artifact = next(item for item in metadata['artifacts'] if item['name'] == 'github-pages')
archive_hash = sha256(archive.read_bytes()).hexdigest()
assert artifact['digest'] == f'sha256:{archive_hash}'
actual = {}
with ZipFile(archive) as zip_file:
    assert zip_file.namelist() == ['artifact.tar']
    with tarfile.open(fileobj=BytesIO(zip_file.read('artifact.tar'))) as tar_file:
        for member in tar_file:
            if member.isdir():
                continue
            assert member.isfile(), member.name
            file_name = member.name.removeprefix('./')
            assert file_name not in actual, file_name
            actual[file_name] = sha256(tar_file.extractfile(member).read()).hexdigest()

assert actual == expected['files_sha256'], sorted(
    name for name in actual.keys() | expected['files_sha256'].keys()
    if actual.get(name) != expected['files_sha256'].get(name)
)
print(json.dumps({'artifact_id': artifact['id'], 'zip_sha256': archive_hash,
                  'source': expected['source'], 'identical_files': len(actual)}, indent=2))
