"""Generic browser checks for every published chapter and appendix."""
from pathlib import Path
import json
import os
from browser import launch, serve
from playwright.sync_api import sync_playwright
ROOT = Path(os.environ.get("TEXTBOOK_TEST_ROOT", Path(__file__).resolve().parents[1]))
manifest=json.loads((ROOT/"src/manifest.json").read_text())
results=[]
units = [
    (collection, c, str(c[key]))
    for collection, key in (("chapters", "number"), ("appendices", "letter"))
    for c in manifest.get(collection, [])
]
with serve(ROOT / "docs") as url, sync_playwright() as p:
    browser=launch(p)
    for collection, c, unit in units:
        for width in (1280,768,390,320):
            page=browser.new_page(viewport={"width":width,"height":900})
            errors=[]
            page.on("pageerror",lambda e:errors.append(str(e)))
            response = page.goto(f"{url}/{collection}/{c['slug']}/index.html")
            assert response.ok, response.status
            page.evaluate("MathJax.startup.promise")
            page.evaluate("""() => document.querySelectorAll('main details').forEach(d=>d.open=true)""")
            page.evaluate("window.renderExpandedMath()")
            page.wait_for_function("""() => [...document.querySelectorAll('main .inline-math,main .display-math')].every(e=>e.querySelector('mjx-container'))""",timeout=60000)
            result=page.evaluate("""() => ({overflow:document.documentElement.scrollWidth>innerWidth+1, mathErrors:document.querySelectorAll('mjx-merror').length, duplicateIds:document.querySelectorAll('[id]').length!==new Set([...document.querySelectorAll('[id]')].map(e=>e.id)).size, broken:[...document.querySelectorAll('main a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).length, unlabelled:[...document.querySelectorAll('main input')].filter(e=>!e.labels.length&&!e.getAttribute('aria-label')&&!e.getAttribute('aria-labelledby')).length, author:document.title.includes('UM Chanpiset')||document.querySelector('main').innerText.includes('UM Chanpiset')})""")
            result.update(unit=unit, width=width, errors=errors)
            results.append(result)
            (ROOT/"audits"/"all-chapters-results.json").write_text(json.dumps(results,indent=2))
            assert not any(result[k] for k in ("overflow","mathErrors","duplicateIds","broken","unlabelled","author","errors")),result
            page.close()
    browser.close()
print("All published chapters and appendices: generic browser checks passed")
