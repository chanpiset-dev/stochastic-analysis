"""Build the Part VI preview from an isolated copy of the checked-out source."""
import html
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from build import build


def check_links(docs):
    pages = {p.resolve(): BeautifulSoup(p.read_text(), 'html.parser') for p in docs.rglob('*.html')}
    links = 0
    for file, page in pages.items():
        for node in page.select('a[href]'):
            url = urlsplit(node['href'])
            if url.scheme or url.netloc:
                continue
            target = (file.parent / unquote(url.path)).resolve() if url.path else file
            if target.is_dir():
                target = target / 'index.html'
            assert target in pages, (file.relative_to(docs), node['href'])
            assert not url.fragment or pages[target].find(id=unquote(url.fragment)), (
                file.relative_to(docs), node['href'])
            links += 1
    print(f'Validated {links} internal link occurrences across {len(pages)} pages.')


def check_part6_math(source, docs, manifest):
    delimiters = r'\\\(.*?\\\)|\\\[.*?\\\]'
    for entry in manifest['chapters'][-4:]:
        manuscript = (source / 'src' / entry['source']).read_text()
        page = BeautifulSoup((docs / 'chapters' / entry['slug'] / 'index.html').read_text(), 'html.parser')
        expected = [html.unescape(value) for value in re.findall(delimiters, manuscript, re.S)]
        actual = re.findall(delimiters, page.main.get_text(), re.S)
        assert actual == expected, (entry['number'], actual, expected)
        ids = [node['id'] for node in page.select('[id]')]
        assert len(ids) == len(set(ids))
        tags = re.findall(r'\\tag\{(\d+\.\d+)\}', manuscript)
        assert tags == [f"{entry['number']}.{i}" for i in range(1, len(tags) + 1)]
        assert all(page.find(id='eq-' + tag.replace('.', '-')) for tag in tags)
        print(f"Chapter {entry['number']}: {len(expected)} math expressions and {len(tags)} equation anchors preserved.")


def main(destination):
    if destination.exists():
        raise FileExistsError(destination)
    with TemporaryDirectory(dir=destination.parent) as workspace:
        source = Path(workspace)
        for directory in ('src', 'assets'):
            shutil.copytree(ROOT / directory, source / directory)
        manifest_file = source / 'src/manifest.json'
        manifest = json.loads(manifest_file.read_text())
        manifest['chapters'] = [entry for entry in manifest['chapters'] if entry['number'] <= 30]
        manifest['appendices'] = [entry for entry in manifest['appendices'] if entry['letter'] in 'ABCDEF']
        assert [entry['number'] for entry in manifest['chapters']] == list(range(1, 31))
        assert {entry['letter'] for entry in manifest['appendices']} == set('ABCDEF')
        manifest_file.write_text(json.dumps(manifest))
        build(source)
        docs = source / 'docs'
        check_links(docs.resolve())
        check_part6_math(source, docs, manifest)
        revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True)
        (docs / 'source-revision.txt').write_text(revision)
        shutil.move(docs, destination)
        print(f'Part VI preview source {revision.strip()}')


if __name__ == '__main__':
    main(Path(sys.argv[1]).resolve())
