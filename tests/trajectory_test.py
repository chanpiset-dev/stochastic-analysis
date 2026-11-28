from pathlib import Path
from playwright.sync_api import sync_playwright
import json
p=Path(__file__).parent
h=(p/'chapter19_v7.html').read_text().replace('<script defer src="vendor/tex-svg.js"></script>','').replace('<script defer src="labs.js"></script>','')
results=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in (1280,390,320):
  page=b.new_page(viewport={'width':width,'height':900});page.set_content(h);page.add_style_tag(path=p/'style.css');page.add_script_tag(path=p/'labs.js');lab=page.locator('[data-lab=particles]');slider=lab.locator('input[type=range]').first
  assert lab.locator('[data-trajectory]').count()==0
  slider.evaluate('(e)=>{e.value=2;e.dispatchEvent(new Event("input"))}');paths=lab.locator('[data-trajectory]');assert paths.count()==6
  d=paths.first.get_attribute('d');assert len(d.split('L'))==21
  assert paths.first.evaluate('(e)=>e.getBoundingClientRect().width>0 && getComputedStyle(e).strokeWidth==="2px"')
  lab.locator('.path-count').select_option('12');assert paths.count()==12
  lab.locator('.show-paths').uncheck();assert paths.count()==0
  lab.locator('.show-paths').check();assert paths.count()==12
  lab.get_by_role('button',name='Reset',exact=True).click();assert slider.input_value()=='0' and paths.count()==0
  slider.evaluate('(e)=>{e.value=2;e.dispatchEvent(new Event("input"))}');assert paths.first.get_attribute('d')==d
  lab.locator('.plot').screenshot(path=str(p/f'trajectories-{width}.png'));results.append({'width':width,'paths':6,'toggle':True,'count':True,'reset':True,'reproducible':True});page.close()
 b.close()
(p/'trajectory-results.json').write_text(json.dumps(results,indent=2))
