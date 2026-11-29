import json,re
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import assert_page_width
ROOT=Path(__file__).resolve().parents[1]
def page_html(slug,js=''):
 h=(ROOT/f'docs/appendices/{slug}/index.html').read_text(); css=(ROOT/'assets/style.css').read_text()
 h=re.sub(r'<link rel="stylesheet"[^>]*>',lambda _: '<style>'+css+'</style>',h)
 h=re.sub(r'<script(?: [^>]*)?>.*?</script>','',h,flags=re.S)
 return h.replace('</body>','<script>'+js+'</script></body>')
def oracle(seed,n):
 a=[]
 for _ in range(n):
  seed=(1664525*seed+1013904223)%2**32;a.append((seed+.5)/2**32)
 return a
js='\n'.join((ROOT/'assets'/f).read_text() for f in ['scientific.js','appendix-h.js'])
results=[]
with sync_playwright() as p:
 b=launch(p)
 for slug in ['g-notation','h-algorithms-and-reproducibility']:
  for width in [1280,768,390,320]:
   page=b.new_page(viewport={'width':width,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.set_content(page_html(slug,js if slug.startswith('h-') else ''))
   if slug.startswith('h-'):
    seed=page.locator('#apph-seed'); count=page.locator('#apph-count'); out=page.locator('[data-reading]')
    assert json.loads(out.get_attribute('data-values'))==[]
    for s in [0,1,10]:
     seed.fill(str(s));count.fill('32'); assert json.loads(out.get_attribute('data-values'))==oracle(s,32)
     page.locator('#apph-reset').click();assert json.loads(out.get_attribute('data-values'))==[]
     count.press('End');assert json.loads(out.get_attribute('data-values'))==oracle(s,32)
    page.locator('#apph-replay').screenshot(path=str(ROOT/f'audits/appendices-gh/replay-{width}.png'))
   page.evaluate(r"window.MathJax={tex:{tagSide:'right',inlineMath:[['\\(','\\)']]},svg:{fontCache:'local'},startup:{typeset:false}}")
   page.add_script_tag(path=str(ROOT/'assets/vendor/tex-svg.js'))
   page.locator('main details').evaluate_all('els=>els.forEach(e=>e.open=true)')
   result=page.evaluate('''async()=>{await MathJax.startup.promise;await MathJax.typesetPromise([document.querySelector('main')]);return {math:document.querySelectorAll('main mjx-container').length,errors:document.querySelectorAll('main mjx-merror').length}}''')
   assert result['math']>= (40 if slug.startswith('g-') else 20) and result['errors']==0 and not errors,(result,errors)
   
   if page.evaluate("document.documentElement.scrollWidth")>width+2: print(slug,width,page.evaluate("()=>[...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>innerWidth+2).slice(0,12).map(e=>[e.tagName,e.className.baseVal||e.className,e.getBoundingClientRect().right])"),flush=True)
   assert_page_width(page,width);results.append(dict(slug=slug,width=width,**result));page.close()
 b.close()
(ROOT/'audits/appendices-gh/browser.json').write_text(json.dumps(results,indent=2));print(json.dumps(results))
