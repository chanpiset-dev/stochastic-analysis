"""Supplementary cross-page/numbering audit for the provisional offline batch.

This does NOT modify the project's task ledger and is not a substitute for G1–G6.
"""
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import unquote
import json,re
ROOT=Path(__file__).resolve().parents[1]
manifest=json.loads((ROOT/'src/manifest.json').read_text())
rows=[]
for n,figs in ((20,2),(21,1),(22,1)):
 entry=next(x for x in manifest['chapters'] if x['number']==n)
 src=ROOT/'src'/entry['source']; generated=ROOT/'docs/chapters'/entry['slug']/'index.html'
 soup=BeautifulSoup(src.read_text(),'html.parser'); page=BeautifulSoup(generated.read_text(),'html.parser')
 src_ids=[x.get('id') for x in soup.select('[id]')]; generated_ids=[x.get('id') for x in page.select('[id]')]
 assert len(src_ids)==len(set(src_ids)),(n,'duplicate source ids')
 assert len(generated_ids)==len(set(generated_ids)),(n,'duplicate generated ids')
 assert len(soup.select('section[id]')) >= 4,(n,'section coverage')
 assert len(soup.select('figure')) == figs,(n,'figure count')
 assert 'UM Chanpiset' not in soup.get_text(),(n,'authorship on chapter')
 assert 'Exercises' not in soup.get_text(),(n,'exercise list')
 tags=re.findall(r'\\tag\{(\d+)\.(\d+)\}',src.read_text()); assert tags, (n,'equation tags missing')
 assert all(int(a)==n for a,b in tags),(n,'wrong equation number')
 eqnums=list(map(int,(b for a,b in tags)))
 assert eqnums==list(range(1,len(eqnums)+1)),(n,'equations not consecutively tagged',eqnums)
 main=page.select_one('main'); links=[a['href'] for a in main.select('a[href]')]
 local=0;cross=0
 for href in links:
  if href.startswith(('http://','https://','mailto:')):continue
  if '#' in href: filepart,anchor=href.split('#',1)
  else:filepart,anchor=href,''
  target=(generated.parent/unquote(filepart)).resolve() if filepart else generated.resolve()
  if target.is_dir():target=target/'index.html'
  assert target.exists(),(n,'broken link file',href)
  if anchor:
   t=BeautifulSoup(target.read_text(),'html.parser')
   assert t.find(id=unquote(anchor)),(n,'broken anchor',href)
  if filepart:cross+=1
  else:local+=1
 assert soup.select('details'),(n,'missing proof/check details')
 rows.append({'chapter':n,'sections':len(soup.select('section[id]')),'figures':figs,'equations':len(tags),'local_links':local,'crosspage_links':cross,'id_count':len(generated_ids),'duplicate_ids':0,'broken_links':0})
print(json.dumps(rows,indent=2))
(ROOT/'audits/batch20-22-structure-results.json').write_text(json.dumps(rows,indent=2)+'\n')
