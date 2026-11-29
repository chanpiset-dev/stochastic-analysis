import math
from scipy.integrate import quad
from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import in_memory_page,assert_page_width

def escape(d):
 a,b,x=-math.sqrt(2),0,-1
 U=lambda y:(y*y-1)**2
 S=lambda y:quad(lambda z:math.exp(U(z)/d),a,y,epsabs=1e-9)[0]
 total=S(b);sx=S(x)
 return quad(lambda y:min(sx,S(y))*(total-max(sx,S(y)))/total*math.exp(-U(y)/d)/d,a,b,points=[x])[0]
with sync_playwright() as p:
 browser=launch(p)
 for n,slug,vals,fn in [(24,'24-random-transitions',[.1,.5,1],escape),(25,'25-population-biology',[.1,1,2],lambda c:math.exp(-1/(4*c))),(26,'26-biological-transport',[0,1,4],lambda t:math.exp(-.5*t))]:
  for width in (1280,768,390,320):
   page=browser.new_page(viewport={'width':width,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(in_memory_page(slug,n));a=page.locator(f'#ch{n}-extra-param');o=page.locator(f'#ch{n}-extra [data-extra-reading]')
   for v in vals:
    a.fill(str(v));actual=float(o.get_attribute('data-benchmark'));expected=fn(v);assert math.isclose(actual,expected,rel_tol=.003 if n==24 else 1e-10,abs_tol=1e-10),(n,v,actual,expected)
   a.focus();a.press('Home');assert float(a.input_value())==float(a.get_attribute('min'));assert not errors,errors;assert_page_width(page,width);page.close();print(n,width,'passed',flush=True)
 browser.close()
