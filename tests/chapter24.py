from pathlib import Path
import math
from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import in_memory_page,assert_page_width
html=in_memory_page('24-random-transitions',24)
with sync_playwright() as p:
 b=launch(p)
 for width in (1280,768,390,320):
  page=b.new_page(viewport={'width':width,'height':900}); errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(html)
  a=page.locator('#ch24-parameter');o=page.locator('#ch24-fig [data-reading]')
  for v in (0.25,1,2):
   a.fill(str(v)); expected=1/(2*v)
   assert math.isclose(float(o.get_attribute('data-benchmark')),expected,abs_tol=1e-10)
  assert not errors,errors
  assert_page_width(page,width);page.close()
 b.close()
print('Chapter 24: benchmark and four widths passed')
