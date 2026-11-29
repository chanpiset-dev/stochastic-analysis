from pathlib import Path
import math
from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import in_memory_page,assert_page_width
html=in_memory_page('25-population-biology',25)
with sync_playwright() as p:
 b=launch(p)
 for width in (1280,768,390,320):
  page=b.new_page(viewport={'width':width,'height':900}); errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(html)
  a=page.locator('#ch25-parameter');o=page.locator('#ch25-fig [data-reading]')
  for v in (0,0.5,1):
   a.fill(str(v)); expected=math.expm1(2*v*v)
   assert math.isclose(float(o.get_attribute('data-benchmark')),expected,abs_tol=1e-10)
  assert not errors,errors
  assert_page_width(page,width);page.close()
 b.close()
print('Chapter 25: benchmark and four widths passed')
