"""Compare the routed Chapter 19 startup with the unchanged gate's inlined fixture."""
import json
from pathlib import Path
import re
import sys

from playwright.sync_api import sync_playwright

root = Path(sys.argv[1])
sys.path.insert(0, str(root / 'tests'))
from browser import launch, serve

chapter = root / 'docs/chapters/19-heat-equation/index.html'
fixture = chapter.read_text()
fixture = re.sub(r'<link rel="stylesheet" href="([^"]+)">',
                 lambda match: '<style>' + (chapter.parent / match[1]).read_text() + '</style>', fixture)
scripts = []
for match in re.finditer(r'<script defer src="([^"]+)"></script>', fixture):
    scripts.append((chapter.parent / match[1]).read_text())
fixture = re.sub(r'<script defer src="([^"]+)"></script>', '', fixture)
fixture = fixture.replace('</body>', ''.join('<script>' + s.replace('</script', '<\\/script') + '</script>'
                                            for s in scripts) + '</body>')

with serve(root / 'docs') as base, sync_playwright() as p, launch(p) as browser:
    for fixture_type in ('inlined', 'routed'):
        for width in (1280, 768, 390, 320):
            page = browser.new_page(viewport={'width': width, 'height': 900})
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            if fixture_type == 'inlined':
                page.set_content(fixture)
            else:
                page.goto(f'{base}/chapters/19-heat-equation/index.html')
            startup = page.evaluate("""() => ({
              ready: document.readyState,
              controls: document.querySelectorAll('[data-lab] input[type=range]').length,
              particleControls: document.querySelectorAll('[data-lab=particles] input[type=range]').length,
              math: Boolean(window.MathJax?.startup?.promise)
            })""")
            assert startup == dict(ready='complete', controls=9, particleControls=4, math=True), (startup, errors)
            particle = page.locator('[data-lab=particles]')
            particle.get_by_role('slider', name='Time').fill('2')
            assert particle.locator('[data-trajectory]').count() == 6
            page.get_by_role('searchbox', name='Search textbook').fill('heat kernel')
            assert page.locator('#search-results a').count()
            assert not errors, errors
            print(json.dumps(dict(fixture=fixture_type, width=width, startup=startup, trajectories=6,
                                  errors=errors)), flush=True)
            page.close()
