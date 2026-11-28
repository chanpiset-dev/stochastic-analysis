from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json
r=Path(__file__).resolve().parents[1];p=r/'docs/chapters/19-heat-equation/index.html';h=p.read_text();h=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (p.parent/m[1]).read_text()+'</style>',h);scripts=[]
def sub(m):
 scripts.append((p.parent/m[1]).read_text());return ''
h=re.sub(r'<script defer src="([^"]+)"></script>',sub,h);h=h.replace('</body>',''.join('<script>'+s.replace('</script','<\\/script')+'</script>' for s in scripts)+'</body>');results=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None,args=['--no-sandbox'])
 for width in [1280,768,390,320]:
  page=b.new_page(viewport={'width':width,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(h);page.evaluate('MathJax.startup.promise');page.locator('#search').fill('heat kernel');hits=page.locator('#search-results a').count();page.evaluate('document.querySelectorAll("main details").forEach(d=>d.open=true)');page.wait_for_timeout(500);lab=page.locator('[data-lab=particles]');lab.locator('input[type=range]').first.fill('2');page.wait_for_timeout(200);detail=lab.locator('svg').first;detail.screenshot(path=str(r/'audits'/f'paths-{width}.png'));paths=detail.locator('[data-trajectory]').count();lab.get_by_role('button',name='Reset',exact=True).click();zero=detail.locator('[data-trajectory]').count()==0;res=dict(width=width,scroll=page.evaluate('document.documentElement.scrollWidth'),hits=hits,paths=paths,reset=zero,errors=errors,math=page.locator('mjx-container').count(),mathErrors=page.locator('mjx-merror').count());lab.locator('.path-count').fill('200');lab.locator('input[aria-label="Time"]').fill('2');res['all_paths']=detail.locator('[data-trajectory]').count();lab.locator('input[aria-label="Samples"]').fill('50');res['clamped']=lab.locator('.path-count').input_value();page.evaluate("async()=>{for(const e of document.querySelectorAll('main .inline-math,main .display-math')){e.scrollIntoView();await new Promise(r=>setTimeout(r,5))}}");page.wait_for_timeout(500);res['final_math']=page.locator('mjx-container').count();res['final_math_errors']=page.locator('mjx-merror').count();a=page.locator('[data-lab=kernel]');a.get_by_role('button',name='Play',exact=True).click();page.wait_for_timeout(220);lab.get_by_role('button',name='Play',exact=True).click();old=a.locator('input[aria-label=Time]').input_value();page.wait_for_timeout(400);res['scheduler']=old==a.locator('input[aria-label=Time]').input_value() and not a.get_by_role('button',name='Play',exact=True).is_disabled();lab.get_by_role('button',name='Pause',exact=True).click();res['unlabelled_inputs']=page.locator('input:not([aria-label])').evaluate_all('(es)=>es.filter(e=>!e.labels.length).length');res['broken_local_anchors']=page.locator('a[href^="#"]').evaluate_all('(es)=>es.filter(e=>!document.getElementById(e.hash.slice(1))).length');results.append(res);page.close()
 b.close()
(r/'audits/generated-results.json').write_text(json.dumps(results,indent=2));print(results)
for row in results:
 assert row['scroll'] <= row['width'], row
 assert row['hits'] > 0 and row['paths']==6 and row['reset'], row
 assert row['all_paths']==200 and row['clamped']=='50', row
 assert row['final_math']>0 and not row['final_math_errors'] and not row['mathErrors'] and not row['errors'], row
 assert row['scheduler'] and not row['unlabelled_inputs'] and not row['broken_local_anchors'], row
