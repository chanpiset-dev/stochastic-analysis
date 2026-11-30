"""Verify Chapter 23–24 generated anchors, section structure and link targets."""
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup

stage = Path(sys.argv[1])
manifest = json.loads((stage / 'src/manifest.json').read_text())
for entry in manifest['chapters']:
    chapter = entry['number']
    if chapter not in (23, 24):
        continue
    source = (stage / 'src' / entry['source']).read_text()
    file = stage / 'docs/chapters' / entry['slug'] / 'index.html'
    page = BeautifulSoup(file.read_text(), 'html.parser')
    ids = [n['id'] for n in page.select('[id]')]
    assert len(ids) == len(set(ids))
    assert manifest['author'] not in page.main.get_text()
    assert len(page.select('main figure')) == chapter - 22
    numbers = re.findall(r'\\tag\{(\d+\.\d+)\}', source)
    assert numbers == [f'{chapter}.{i+1}' for i in range(len(numbers))]
    assert all(page.find(id='eq-'+n.replace('.', '-')) for n in numbers)
    checked = 0
    for anchor in page.select('a[href]'):
        href = urlsplit(anchor['href'])
        if href.scheme or href.netloc:
            continue
        target = file.parent / unquote(href.path) if href.path else file
        if target.is_dir():
            target /= 'index.html'
        assert target.is_file(), anchor['href']
        if href.fragment:
            soup = page if target.resolve() == file.resolve() else BeautifulSoup(target.read_text(), 'html.parser')
            assert soup.find(id=unquote(href.fragment)), anchor['href']
        checked += 1
    print(json.dumps(dict(chapter=chapter, equation_tags=len(numbers), ids=len(ids), local_links=checked)))
