"""Static inventory, link integrity and equation-anchor regression; not proof certification."""
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlsplit, unquote
import json,re
from collections import Counter
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'src/manifest.json').read_text()); inventory=[]; errors=[]; cache={}
def parse(p):
 p=p.resolve()
 if p not in cache: cache[p]=BeautifulSoup(p.read_text(),'html.parser')
 return cache[p]
for collection in ('chapters','appendices'):
 for entry in manifest[collection]:
  source=parse(root/'src'/entry['source']); p=root/'docs'/collection/entry['slug']/'index.html'; page=parse(p)
  ids=Counter(e['id'] for e in page.select('[id]')); errors.extend(f'{p.name}: duplicate {i}' for i,n in ids.items() if n>1)
  tags=[]; links=0
  for e in source.select('.display-math,.math-block'):
   for tag in re.findall(r'\\tag\{([\dA-H.]+)\}',e.get_text()):
    tags.append(tag)
    if not page.find(id='eq-'+tag.replace('.','-')): errors.append(f'{entry["source"]}: missing equation {tag}')
  for a in page.select('a[href]'):
   u=urlsplit(a['href']);
   if u.scheme or u.netloc: continue
   links+=1; q=p.parent/unquote(u.path) if u.path else p
   if q.is_dir(): q=q/'index.html'
   if not q.exists() or (u.fragment and not parse(q).find(id=unquote(u.fragment))): errors.append(f'{entry["source"]}: broken {a["href"]}')
  statements=[]
  for h in source.select('.theorem h3'):
   box=h.parent; nxt=box.find_next_sibling(); proof=box.select_one('details')
   if not proof:
    for sib in box.next_siblings:
     if getattr(sib,'name',None)=='details': proof=sib;break
     if getattr(sib,'name',None) in ('div','section','article','h2','h3','figure'):break
   statements.append({'heading':h.get_text(' ',strip=True),'proof_present':bool(proof)})
  inventory.append({'unit':entry['source'],'sections':len(source.select('section[id]')),'statements':statements,'equations':tags,'links':links})
report={'units':inventory,'errors':errors,'totals':{'units':len(inventory),'statements':sum(len(i['statements']) for i in inventory),'equations':sum(len(i['equations']) for i in inventory),'links':sum(i['links'] for i in inventory)}}
(root/'audits/global-academic/inventory.json').write_text(json.dumps(report,indent=2));print(report['totals']);print(errors);assert not errors
