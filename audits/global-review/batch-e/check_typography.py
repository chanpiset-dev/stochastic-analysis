"""Check representative numbered display layout in the reader."""
import json
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

stage = Path(sys.argv[1])
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve

cases = [('chapters/18-markov-semigroups', 'eq-18-2'), ('appendices/d-partial-differential-equations', 'eq-D-2')]
with serve(stage / 'docs') as base, sync_playwright() as p, launch(p) as browser:
    for unit, anchor in cases:
        for width in (1280, 768, 390, 320):
            page = browser.new_page(viewport={'width': width, 'height': 950})
            assert page.goto(f'{base}/{unit}/index.html').ok
            equation = page.locator('#' + anchor)
            disclosure = equation.locator('xpath=ancestor::details[1]')
            if disclosure.count():
                assert not equation.is_visible()
                disclosure.locator('summary').press('Enter')
                assert equation.is_visible()
            page.evaluate('window.renderExpandedMath()')
            result = equation.evaluate("""el => {
                const container = el.querySelector('mjx-container');
                const label = container.querySelector('[data-mml-node="mlabeledtr"]');
                return {
                    centered: getComputedStyle(container).textAlign === 'center',
                    rightTagged: MathJax.config.tex.tagSide === 'right' && Boolean(label),
                    pageWidth: document.documentElement.scrollWidth
                };
            }""")
            assert result['centered'] and result['rightTagged'] and result['pageWidth'] <= width+1, result
            print(json.dumps(dict(unit=unit, width=width, **result)), flush=True)
            if width == 390 and unit.startswith('chapters'):
                equation.screenshot(path=Path(sys.argv[2]) / 'chapter18-dynkin-390.png')
            page.close()
