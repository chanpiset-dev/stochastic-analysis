"""Supplementary full-chapter MathJax audit using offline, in-memory Chromium.
Not a substitute for repository's full routed-page/CI/physical-device gates.
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser import launch
from offline_figure import in_memory_page, assert_page_width
ROOT=Path(__file__).resolve().parents[1]
results=[]
with sync_playwright() as p:
 browser=launch(p)
 for n,slug in ((28,'28-arbitrage-and-replication'),(29,'29-black-scholes-theory'),(30,'30-advanced-pricing-and-limitations')):
  for width in (1280,768,390,320):
   page=browser.new_page(viewport={'width':width,'height':900},reduced_motion='reduce')
   errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.set_content(in_memory_page(slug,n),wait_until='domcontentloaded')
   page.evaluate(r"window.MathJax={tex:{tagSide:'right',inlineMath:[['\\(','\\)']]},svg:{fontCache:'local'},startup:{typeset:false}}")
   page.add_script_tag(path=str(ROOT/'assets/vendor/tex-svg.js'))
   result=page.evaluate("""async()=>{await MathJax.startup.promise; await MathJax.typesetPromise([document.querySelector('main')]); return {math:document.querySelectorAll('main mjx-container').length,mathErrors:document.querySelectorAll('main mjx-merror').length};}""")
   page.locator("main details").evaluate_all("els => els.forEach(el => el.open = true)")
   # The same width check is repeated after mathematical typesetting.
   result['scrollWidth']=page.evaluate('document.documentElement.scrollWidth')
   result.update(chapter=n,width=width,jsErrors=errors)
   results.append(result)
   assert result['math']>=15 and result['mathErrors']==0 and not errors,result
   if result["scrollWidth"]>width+2: print(n,width,page.evaluate("""()=>[...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>innerWidth+2).slice(0,15).map(e=>[e.tagName,e.className.baseVal||e.className,e.getBoundingClientRect().right])"""),flush=True)
   assert_page_width(page,width)
   page.close()
 browser.close()
output=ROOT/'audits/finance-batch/mathjax-results.json';output.write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
