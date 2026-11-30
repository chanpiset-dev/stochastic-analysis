from hashlib import sha256
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit
from bs4 import BeautifulSoup

stage, out = (Path(arg) for arg in sys.argv[1:])
app_source = stage / 'src/appendices/g.html'
registry = BeautifulSoup(app_source.read_text(), 'html.parser')
chapters = json.loads((stage / 'src/manifest.json').read_text())['chapters']
prev = json.loads(Path('audits/integration-batch5/appG-registry.json').read_text())
old_by_href = {row['target_href']: row for row in prev}
rows = []
for item in registry.select('dt + dd > a'):
    href = item['href']
    url = urlsplit(href)
    slug = Path(url.path).parent.name
    chapter = next(row for row in chapters if row['slug'] == slug)
    source = stage / 'src' / chapter['source']
    chapter_html = BeautifulSoup(source.read_text(), 'html.parser')
    target = chapter_html.find(id=url.fragment)
    assert target, href
    heading = target if target.name in ('h2', 'h3', 'h4') else target.find(['h2', 'h3', 'h4'])
    assert heading, href
    section = ' '.join(heading.stripped_strings)
    recorded = old_by_href[href]['section']
    rows.append(dict(symbol=item.parent.find_previous_sibling('dt').get_text(' ', strip=True),
                     target_href=href, source=str(source.relative_to(stage)),
                     section=section, previous_section=recorded,
                     source_sha256=sha256(source.read_bytes()).hexdigest()))
assert len(rows) == len(prev) == 40
assert len({item['source'] for item in rows}) == 30
assert {item['target_href'] for item in rows} == set(old_by_href)
out.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
for row in rows:
    if row['section'] != row['previous_section']:
        print(row['source'], row['previous_section'], '=>', row['section'])
print('Checked 40 registry targets against the current manuscript sections of all 30 chapters.')
