from pathlib import Path
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(args=['--no-sandbox'])
    for width in (1280,390,320):
        page=browser.new_page(viewport={'width':width,'height':900})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto((r/'docs/chapters/01-measure-theory/index.html').as_uri())
        page.locator('#blocks').select_option('8')
        assert page.locator('#block-count').inner_text()=='256 measurable events'
        page.locator('#cantor').fill('4')
        assert page.locator('#cantor-plot rect').count()==16
        page.locator('#threshold').fill('1')
        assert '1.000' in page.locator('#threshold-value').inner_text()
        page.locator('#dyadic').fill('4')
        assert page.locator('#simple-plot rect').count()==16
        assert not errors, errors
        page.close()
    browser.close()
print('Chapter 1 interactive smoke checks passed')
