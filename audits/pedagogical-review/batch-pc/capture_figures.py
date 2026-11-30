"""Capture two evolved figure states from the generated reader."""
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

stage, output = map(Path, sys.argv[1:])
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve

figures = [
    ('26-biological-transport', 'ch26-extra', 'ch26-extra-param', '2'),
    ('27-market-models', 'ch27-discount', 'ch27-time', '3'),
]
with serve(stage / 'docs') as base, sync_playwright() as playwright:
    with launch(playwright) as browser:
        for chapter, figure_id, slider_id, value in figures:
            page = browser.new_page(viewport={'width': 390, 'height': 950})
            assert page.goto(f'{base}/chapters/{chapter}/index.html').ok
            page.wait_for_function("typeof window.renderExpandedMath === 'function'")
            page.evaluate('window.renderExpandedMath()')
            figure = page.locator('#'+figure_id)
            figure.locator('#'+slider_id).fill(value)
            assert figure.get_by_role('button', name='Play').is_enabled()
            assert figure.locator('mjx-merror').count() == 0
            figure.screenshot(path=output / f'{figure_id}-active-time-390.png', animations='disabled')
            print(f'Captured {figure_id} at {figure.locator(f"output[for={slider_id}]").inner_text()}')
            page.close()
