from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
root=Path.cwd()
sys.path.insert(0,str(root/'tests'))
from browser import launch, serve
with serve(root/'docs') as base, sync_playwright() as pw:
    browser=launch(pw)
    page=browser.new_page(viewport={'width':390,'height':900})
    page.goto(f'{base}/chapters/14-sde-theory/')
    page.evaluate('MathJax.startup.promise')
    page.locator('main details').evaluate_all('elements => elements.forEach(e => e.open = true)')
    page.evaluate('window.renderExpandedMath()')
    main=page.locator('main')
    print('Raw inline delimiters in rendered text:',main.inner_text().count('\\('))
    print('Unrendered math blocks:',main.locator('.math-block:not(:has(mjx-container))').count())
    browser.close()
