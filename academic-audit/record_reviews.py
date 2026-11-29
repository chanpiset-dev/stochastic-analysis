"""Create a source-bound record from actual academic and adversarial findings."""
from bs4 import BeautifulSoup
from pathlib import Path
from hashlib import sha256
import json
import sys

root = Path(__file__).resolve().parents[1]
audit = root / 'audits/academic-autonomous'
progress = json.loads((root/'academic-audit/ACADEMIC_PROGRESS.json').read_text())
units = {item['id']: item for item in progress['units']}

with Path(sys.argv[1]).open() as evidence:
    reviews = json.load(evidence)
for unit, record in reviews.items():
    dest = audit/unit
    dest.mkdir(exist_ok=True)
    path = units[unit]['source']
    source = root/path
    digest = sha256(source.read_bytes()).hexdigest()
    soup = BeautifulSoup(source.read_text(),'html.parser')
    inventory = []
    for heading in soup.select('h3'):
        parent = heading.parent
        body = [n.get_text(' ', strip=True) for n in parent.find_all(
            ('p','div','ol','ul','figcaption','fieldset'),recursive=False)]
        section = heading.find_parent('section')
        inventory.append(dict(locator=heading.get('id') or heading.get_text(' ',strip=True),
                              section=section.get('id') if section else None, line=heading.sourceline,
                              statement=body))
    for block in soup.select('section > p, section > .display-math, section > .math-block'):
        section = block.find_parent('section')
        inventory.append(dict(section=section.get('id') if section else None,
                              line=block.sourceline, statement=block.get_text(' ',strip=True)))
    (dest/'statements.json').write_text(json.dumps(dict(source=path,sha256=digest,statements=inventory),indent=2)+'\n')
    (dest/'REVIEW.md').write_text(f'# {unit} manuscript, pedagogy and figures\n\n{record["first_pass"]}\n')
    (dest/'ADVERSARIAL.md').write_text(f'# {unit} independent adversarial review\n\n{record["independent"]}\n\n'
                                     f'Reviewer source SHA-256 {record["reviewed_sha256"]}. Final source SHA-256 {digest}.\n')
