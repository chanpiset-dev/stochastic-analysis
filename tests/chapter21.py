"""Chapter 21 exact interval exit and occupation figure checks."""
from pathlib import Path
import math
from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import in_memory_page,assert_page_width
ROOT=Path(__file__).resolve().parents[1]
html=in_memory_page('21-elliptic-boundary',21)

# Independent quadrature benchmark for the Green occupation density on [0,1].
def green(x,y,D):return min(x,y)*(1-max(x,y))/D
for D in (.25,.5,1,2):
 for x in (0,.1,.3,.5,.7,.9,1):
  n=20000;dx=1/n
  occupancy=sum(green(x,(j+.5)*dx,D)*dx for j in range(n))
  assert math.isclose(occupancy,x*(1-x)/(2*D),abs_tol=1e-9),(x,D,occupancy)
with sync_playwright() as p:
 browser=launch(p)
 for width in (1280,768,390,320):
  page=browser.new_page(viewport={'width':width,'height':900},reduced_motion='reduce');errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(html,wait_until='domcontentloaded')
  pos=page.locator('#ch21-position');d=page.locator('#ch21-diffusivity');out=page.locator('#ch21-fig-exit [data-reading]')
  assert page.locator('#ch21-fig-exit svg polyline').count()==2
  for D in (.25,.5,1,2):
   d.fill(str(D))
   for x in (0,.3,.5,.75,1):
    pos.fill(str(x))
    assert abs(float(out.get_attribute('data-right'))-x)<1e-12
    assert abs(float(out.get_attribute('data-left'))-(1-x))<1e-12
    assert math.isclose(float(out.get_attribute('data-mean')),x*(1-x)/(2*D),abs_tol=1e-12)
  pos.focus();pos.press('Home');assert float(pos.input_value())==0
  pos.press('End');assert float(pos.input_value())==1
  assert not errors,errors
  assert_page_width(page,width)
  pos.fill('0.3');d.fill('1')
  dst=ROOT/'audits'/'offline-figures'/f'ch21-fig-exit-{width}.png';dst.parent.mkdir(parents=True,exist_ok=True)
  page.locator('#ch21-fig-exit').screenshot(path=str(dst));page.close()
 browser.close()
print('Chapter 21 Green kernel, exit probabilities, mean duration, controls and four-width render passed')
