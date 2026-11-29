"""Chapter 22 exact potential/source benchmarks and browser figure checks."""
from pathlib import Path
import math
from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import in_memory_page,assert_page_width
ROOT=Path(__file__).resolve().parents[1]
html=in_memory_page('22-feynman-kac',22)
def benchmark(c,t):
 terminal=math.exp(-c*t)
 source=0.5*t if c==0 else -.5*math.expm1(-c*t)/c
 return terminal,source,terminal+source
for c in (0,.25,.5,1,2):
 for t in (0,.1,1,2,4):
  a,b,total=benchmark(c,t)
  assert math.isclose(a+b,total,abs_tol=1e-12)
  if c!=0:assert math.isclose(b,.5*sum(math.exp(-c*(j+.5)*t/20000)*t/20000 for j in range(20000)),abs_tol=3e-9)
  else:assert total==1+.5*t
with sync_playwright() as p:
 browser=launch(p)
 for width in (1280,768,390,320):
  page=browser.new_page(viewport={'width':width,'height':900},reduced_motion='reduce');errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(html,wait_until='domcontentloaded')
  h=page.locator('#ch22-horizon');c=page.locator('#ch22-potential');out=page.locator('#ch22-fig-potential [data-reading]')
  assert page.locator('#ch22-fig-potential svg polyline').count()==3
  for C in (0,.25,.5,1,2):
   c.fill(str(C))
   for T in (0,1,2,4):
    h.fill(str(T))
    want=benchmark(C,T)
    for key,val in zip(('terminal','source','total'),want):
     assert math.isclose(float(out.get_attribute('data-'+key)),val,rel_tol=0,abs_tol=1e-12),(key,C,T,val)
  h.focus();h.press('Home');assert float(h.input_value())==0
  h.press('End');assert float(h.input_value())==4
  assert not errors,errors
  assert_page_width(page,width)
  h.fill('2');c.fill('0.5')
  dst=ROOT/'audits'/'offline-figures'/f'ch22-fig-potential-{width}.png';dst.parent.mkdir(parents=True,exist_ok=True)
  page.locator('#ch22-fig-potential').screenshot(path=str(dst));page.close()
 browser.close()
print('Chapter 22 constant-potential quadrature, source limit, controls and four-width render passed')
