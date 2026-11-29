from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import in_memory_page,assert_page_width
import math
with sync_playwright() as p:
 b=launch(p)
 for width in (1280,768,390,320):
  page=b.new_page(viewport={'width':width,'height':900}); errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(in_memory_page('30-advanced-pricing-and-limitations',30))
  a=page.locator('#ch30-parameter');o=page.locator('#ch30-fig [data-reading]')
  for v in [0, 1, 2]:
   a.fill(str(v))
   assert abs(float(o.get_attribute('data-benchmark'))-(max(v,1)))<1e-6
  a.press("Home");assert float(a.input_value())==0
  assert not errors,errors
  assert_page_width(page,width);page.close()
 b.close()
print("Four viewport checks passed")
