from pathlib import Path
from playwright.sync_api import sync_playwright
from browser import launch, serve
r=Path(__file__).resolve().parents[1]
with serve(r / "docs") as url, sync_playwright() as p:
    browser=launch(p)
    for width in (1280,768,390,320):
        page=browser.new_page(viewport={'width':width,'height':900})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        response = page.goto(url + "/chapters/01-measure-theory/index.html")
        assert response.ok
        page.locator('#blocks').fill('3')
        assert page.locator('#block-count').inner_text()=='256 measurable events'
        assert page.locator('#partition button').count()==8
        page.locator('#partition button').nth(1).click()
        assert '{1, 2}' in page.locator('#selected-event').inner_text()
        assert page.locator('#roadmap').count()==0
        assert page.locator('main input[type=range]').count()==page.locator('.parameter-value').count()
        assert page.locator('.figure-control input[type=range]').count()==page.locator('.parameter-value').count()
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
        page.locator('#cantor').fill('4')
        assert page.locator('#cantor-plot rect').count()==16
        page.locator('#threshold').fill('1')
        assert '1.000' in page.locator('#threshold-value').inner_text()
        page.locator('#threshold').press('Home')
        assert page.locator('#threshold').input_value() == '0'
        page.locator('#threshold').press('End')
        assert page.locator('#threshold').input_value() == '1'
        page.locator('#dyadic').fill('4')
        assert page.locator('#simple-plot rect').count()==16
        assert page.locator('#simple-plot .step-segment').count()==16
        assert page.locator('#simple-plot .included').count()==17
        assert page.locator('#simple-plot .excluded').count()==16
        page.locator('#dyadic').press('End')
        assert page.locator('#simple-plot .included').count() == 65
        assert page.locator('#simple-plot .excluded').count() == 64
        assert 'supremum error equals 0.015625' in page.locator('#dyadic-value').inner_text()
        assert page.locator('.venn-panel > svg').count()==6
        assert page.locator('#setops').count()==0
        page.locator('#continuity').fill('4')
        assert '0.800' in page.locator('#continuity-value').inner_text()
        page.locator('#rationals').fill('10')
        assert page.locator('#rationals-plot circle').count()==11
        page.locator('#extension-step').fill('4')
        assert page.locator('#extension-step-value').inner_text()=='Complete measure'
        page.locator('#pushforward-threshold').fill('25')
        assert '0.5000' in page.locator('#pushforward-threshold-value').inner_text()
        page.locator('main details').first.evaluate('(e)=>e.open=true')
        page.locator('main .inline-math').first.scroll_into_view_if_needed()
        page.locator('main .inline-math mjx-container').first.wait_for(timeout=20000)
        assert page.evaluate("""() => {const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);return ids.length===new Set(ids).size}"""), 'Duplicate DOM IDs'
        assert not errors, errors
        assert 'UM Chanpiset' not in page.locator('main').inner_text()
        assert 'UM Chanpiset' not in page.title()
        assert page.evaluate("""() => [...document.querySelectorAll('main a[href^="#"]')].every(a=>document.getElementById(a.hash.slice(1)))""")
        assert page.evaluate("""() => [...document.querySelectorAll('main .theorem h3')].every(h=>h.closest('section'))""")
        page.close()
    browser.close()
print('Chapter 1 interactive smoke checks passed')
