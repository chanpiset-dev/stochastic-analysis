"""Verify the integrated evidence, formal text, built links and figure inventory."""
from hashlib import sha256
import html
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup

repo, stage, out = map(Path, sys.argv[1:])
baseline = '41aae0e88bec2afc57ecb3026559cdbfe9156264'
audit = repo / 'audits/pedagogical-review'
manifest = json.loads((stage / 'src/manifest.json').read_text())
inventory = json.loads((audit / 'simulation-inventory.json').read_text())
coverage = json.loads((audit / 'coverage.json').read_text())['units']

def checksum(data):
    return sha256(data).hexdigest()

def git_file(name):
    return subprocess.check_output(['git', '-C', str(repo), 'show', f'{baseline}:{name}'])

prior_files = json.loads((audit / 'batch-pe/evidence-hashes.json').read_text())['sha256']
for name, hash_value in prior_files.items():
    assert checksum(git_file(name)) == hash_value, name
assert len(coverage) == 38 and all(len(row['criteria']) == 13 for row in coverage)
assert all(c['status'] in ('reviewed', 'not applicable') for row in coverage for c in row['criteria'].values())
assert len(inventory) == 63
figures = {(el['unit'], el['figure']): el for el in inventory}
assert len(figures) == len(inventory)
discovered = set()
math_pattern = r'\\\(.*?\\\)|\\\[.*?\\\]'
records = []
chapter_pages = {}

def parse(source):
    return BeautifulSoup(source, 'html.parser')

def formal(soup):
    return [node.get_text(' ', strip=True) for node in soup.select(
        'main .definition, main .theorem, main .remark, main .example, main details')]

def load(path):
    if path not in chapter_pages:
        chapter_pages[path] = parse(path.read_bytes())
    return chapter_pages[path]

for collection in ('chapters', 'appendices'):
    for row in manifest[collection]:
        unit = f'ch{row["number"]:02}' if collection == 'chapters' else f'app{row["letter"]}'
        path = f'src/{row["source"]}'
        before, after = git_file(path), (stage / path).read_bytes()
        assert (repo / path).read_bytes() == after, path
        if before != after:
            assert unit == 'ch18', path
            prior = parse(b'<main>'+before+b'</main>')
            revised = parse(b'<main>'+after+b'</main>')
            for page in (prior, revised):
                changed = page.select_one('#generator > details > p')
                assert changed and 'Dynkin' in changed.get_text()
                changed.string = changed.get_text().split('The scalar fundamental theorem', 1)[1]
            assert formal(prior) == formal(revised), path
        built = stage / 'docs' / collection / row['slug'] / 'index.html'
        soup = load(built)
        source_math = [html.unescape(x) for x in re.findall(math_pattern, after.decode(), re.S)]
        assert source_math == re.findall(math_pattern, soup.main.get_text(), re.S), path
        ids = [x['id'] for x in soup.select('[id]')]
        assert len(ids) == len(set(ids)), path
        tags = re.findall(r'\\tag\{([^}]+)\}', after.decode())
        assert all('eq-' + tag.replace('.', '-') in ids for tag in tags), path
        links = 0
        for anchor in soup.select('.layout a[href]'):
            url = urlsplit(anchor['href'])
            if url.scheme or url.netloc:
                continue
            dest = (built.parent / unquote(url.path)).resolve() if url.path else built
            if dest.is_dir():
                dest /= 'index.html'
            assert dest.is_file(), (path, anchor['href'])
            if url.fragment:
                assert load(dest).find(id=unquote(url.fragment)), (path, anchor['href'])
            links += 1
        for fig in soup.select('main figure, main [data-lab]'):
            key = (unit, fig.get('id') or fig.get('data-lab'))
            item = figures[key]
            discovered.add(key)
            if fig.has_attr('data-lab') or key[1] == 'ch20-fig-current':
                assert item['classification'].startswith('time-dependent')
            else:
                assert bool(fig.select_one('[data-play]')) == item['classification'].startswith('time-dependent'), key
        records.append(dict(unit=unit, path=path, before_sha256=checksum(before), after_sha256=checksum(after),
                            math=len(source_math), numbered_equations=len(tags), internal_links=links))
assert discovered == set(figures)
out.write_text(json.dumps(records, indent=2) + '\n')
timed = sum(f['classification'].startswith('time-dependent') for f in inventory)
print(f'{len(prior_files)} P-E evidence hashes, {len(records)} manifests and {len(inventory)} figures verified.')
print(f'{timed} time-dependent figures and {len(inventory)-timed} static or index-based figures.')
print(f'{sum(x["math"] for x in records)} source formulas, {sum(x["numbered_equations"] for x in records)} equation anchors, '
      f'{sum(x["internal_links"] for x in records)} internal link occurrences verified.')
