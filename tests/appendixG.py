from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlsplit,unquote
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'docs/appendices/g-notation/index.html'
s=BeautifulSoup(p.read_text(),'html.parser')
links=s.select('main dl a'); chapters=set()
for a in links:
 u=urlsplit(a['href']); target=(p.parent/unquote(u.path)).resolve(); assert target.is_file(),target
 assert BeautifulSoup(target.read_text(),'html.parser').find(id=u.fragment),a['href']
 chapters.add(target.parent.name[:2])
assert chapters=={f'{i:02}' for i in range(1,31)},chapters
print(f'{len(links)} registry links resolve; all 30 chapters represented')
