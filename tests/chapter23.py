from pathlib import Path
import math
from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import in_memory_page,assert_page_width
html=in_memory_page('23-statistical-physics',23)
with sync_playwright() as p:
 b=launch(p)
 for width in (1280,768,390,320):
  page=b.new_page(viewport={'width':width,'height':900}); errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(html)
  a=page.locator('#ch23-parameter');o=page.locator('#ch23-fig [data-reading]')
  for v in (0.25,1,2):
   a.fill(str(v)); expected=1/math.sqrt(2*math.pi*v)
   assert math.isclose(float(o.get_attribute('data-benchmark')),expected,abs_tol=1e-10)
   for time in (0,1,5):
    page.locator("#ch23-time").fill(str(time))
    assert math.isclose(float(o.get_attribute("data-mean")),2*math.exp(-time),abs_tol=1e-12)
    assert math.isclose(float(o.get_attribute("data-variance")),math.exp(-2*time)+v*(1-math.exp(-2*time)),abs_tol=1e-12)
   page.locator("#ch23-time").press("Home")
   assert float(o.get_attribute("data-variance"))==1
  assert not errors,errors
  assert_page_width(page,width);page.close()
 b.close()
print('Chapter 23: benchmark and four widths passed')
