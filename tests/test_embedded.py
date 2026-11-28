from playwright.sync_api import sync_playwright
from pathlib import Path
import re,json
p=Path(__file__).resolve().parent; h=(p/'chapter19_v7.html').read_text();h=h.replace('<link rel="stylesheet" href="style.css">','<style>'+ (p/'style.css').read_text()+'</style>');h=h.replace('<script defer src="vendor/tex-svg.js"></script>','<script>'+ (p/'vendor/tex-svg.js').read_text().replace('</script','<\\/script')+'</script>');h=h.replace('<script defer src="labs.js"></script>','');h=h.replace('</body>','<script>'+ (p/'labs.js').read_text()+'</script></body>')
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); results=[]
 for width in [1280,768,390,320]:
  page=b.new_page(viewport={'width':width,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(h,wait_until='load');page.evaluate('MathJax.startup.promise');page.evaluate('document.querySelectorAll("main details").forEach(d=>d.open=true)');page.wait_for_timeout(200); r=page.evaluate('''()=>({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,proofMath:document.querySelectorAll('.theorem details mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,overflowElements:[...document.querySelectorAll('main,section,article,details,.lab,mjx-container')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).slice(0,8).map(e=>[e.tagName,e.className.toString(),e.getBoundingClientRect().right])})''');r['errors']=errors;r['labs']=[]
  for lab in page.locator('.lab').all():
   slider=lab.locator('input').first; initial=slider.input_value();lab.get_by_role('button',name='Play',exact=True).click();page.wait_for_timeout(420);progress=float(slider.input_value())>0;lab.get_by_role('button',name='Pause',exact=True).click(); paused=slider.input_value();page.wait_for_timeout(220);stable=paused==slider.input_value();lab.get_by_role('button',name='Reset',exact=True).click();r['labs'].append({'initial':initial,'play':progress,'pause':stable,'reset':slider.input_value()=='0'})
  results.append(r);page.close()
 b.close()
(p/'v7-test-results.json').write_text(json.dumps(results,indent=2));print(json.dumps(results,indent=2))
