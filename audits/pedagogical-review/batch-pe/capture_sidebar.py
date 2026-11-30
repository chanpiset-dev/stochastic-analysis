"""Capture the contextual search and contents at representative desktop and mobile widths."""
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

stage, out = map(Path, sys.argv[1:])
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve

with serve(stage / 'docs') as base, sync_playwright() as p, launch(p) as browser:
    for width in (1280, 390):
        page = browser.new_page(viewport={'width': width, 'height': 950})
        assert page.goto(f'{base}/chapters/18-markov-semigroups/index.html').ok
        sidebar = page.locator('.layout > aside')
        sidebar.get_by_role('searchbox').fill('the feller property')
        assert sidebar.locator('#search-results a').filter(has_text='The Feller property').first.is_visible()
        if width == 390:
            sidebar.locator('#nav summary').press('Enter')
        sidebar.screenshot(path=out / f'sidebar-{width}.png')
        page.close()
print('Saved desktop and mobile Chapter 18 sidebar and search.')
