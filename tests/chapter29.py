from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import in_memory_page,assert_page_width
import math
with sync_playwright() as p:
 b=launch(p)
 for width in (1280,768,390,320):
  page=b.new_page(viewport={'width':width,'height':900}); errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(in_memory_page('29-black-scholes-theory',29))
  a=page.locator('#ch29-parameter');o=page.locator('#ch29-fig [data-reading]')
  for v in [0, 0.5, 1]:
   a.fill(str(v))
   assert abs(float(o.get_attribute('data-benchmark'))-(0))<1e-6
   assert math.isclose(float(o.get_attribute("data-value")),math.exp(.26*v),abs_tol=1e-12)
  a.press("Home");assert float(a.input_value())==0
  assert not errors,errors
  assert_page_width(page,width);page.close()
 b.close()
print("Four viewport checks passed")
