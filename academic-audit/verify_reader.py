"""Validate the actual routed reader, including late DOM additions and disclosure toggles."""
import json
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))
from browser import launch, serve

manifest = json.loads((ROOT / 'src/manifest.json').read_text())
target = Path(sys.argv[1])
results = []

with serve(ROOT / 'docs') as base, sync_playwright() as playwright:
    with launch(playwright) as browser:
        for collection in ('chapters', 'appendices'):
            for unit in manifest[collection]:
                page = browser.new_page(viewport={'width': 768, 'height': 950})
                errors = []
                favicon_errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                def record_console(message):
                    if message.type == 'error':
                        entry = dict(message=message.text, location=message.location)
                        if message.location.get('url') == f'{base}/favicon.ico':
                            favicon_errors.append(entry)
                        else:
                            errors.append(entry)

                page.on('console', record_console)
                page.on('requestfailed', lambda request: errors.append(f'{request.url} {request.failure}'))
                assert page.goto(f"{base}/{collection}/{unit['slug']}/").ok
                page.evaluate('MathJax.startup.promise')
                page.wait_for_function('typeof window.renderExpandedMath === "function"')
                row = dict(unit=unit['slug'], closed=0, pre_rendered=0, errors=errors, favicon_errors=favicon_errors)
                row.update(page.evaluate("""async () => {
                    await window.renderExpandedMath();
                    const closed = [...document.querySelectorAll('main details:not([open])')];
                    const hidden = [...new Set(closed.flatMap(n =>
                        [...n.querySelectorAll('.inline-math,.display-math,.math-block')]))]
                        .filter(n => {
                            const detail = n.closest('details:not([open])');
                            return !detail.querySelector(':scope > summary')?.contains(n);
                        });
                    return {closed: closed.length, hidden: hidden.length,
                        pre_rendered: hidden.filter(n => n.querySelector('mjx-container')).length};
                }"""))
                page.evaluate("""() => {
                    for (const detail of document.querySelectorAll('main details')) detail.open = true;
                }""")
                page.evaluate('window.renderExpandedMath()')
                row.update(page.evaluate(r"""() => {
                    const main = document.querySelector('main');
                    const math = [...main.querySelectorAll('.inline-math,.display-math,.math-block')];
                    const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
                    const raw = [];
                    for (let t = walker.nextNode(); t; t = walker.nextNode()) {
                        if (!t.parentElement.closest('code,pre,script,style,svg,mjx-container')
                            && /\\[()[\]]/.test(t.data)) raw.push(t.data.trim().slice(0, 110));
                    }
                    const hrefs = [...main.querySelectorAll('a[href]')].map(a => a.href)
                        .filter(href => href.startsWith(location.origin));
                    return {rendered: math.filter(n => n.querySelector('mjx-container')).length,
                        theorem_math: main.querySelectorAll('.theorem mjx-container').length,
                        disclosure_math: main.querySelectorAll('details mjx-container').length,
                        unrendered: math.filter(n => !n.querySelector('mjx-container')).length,
                        raw, math_errors: main.querySelectorAll('mjx-merror').length,
                        hrefs: [...new Set(hrefs)]};
                }"""))
                page.evaluate(r"""() => {
                    const section = document.createElement('section');
                    section.id = 'verification-inserted';
                    section.innerHTML = String.raw`<p>Prose \(x+1\)</p>
                        <div class="theorem"><div class="math-block">\[a=b\]</div></div>
                        <details><summary>Proof</summary><p>Then \(x=2\).</p></details>`;
                    document.querySelector('main').prepend(section);
                }""")
                page.wait_for_function("""document.querySelectorAll(
                    '#verification-inserted > :not(details) mjx-container').length === 2""")
                assert page.locator('#verification-inserted details mjx-container').count() == 0
                page.locator('#verification-inserted summary').click()
                page.wait_for_function("""document.querySelectorAll(
                    '#verification-inserted details mjx-container').length === 1""")
                page.locator('#verification-inserted summary').click()
                page.locator('#verification-inserted summary').click()
                page.evaluate('window.renderExpandedMath()')
                row['inserted_math'] = page.locator('#verification-inserted mjx-container').count()
                row['inserted_errors'] = page.locator('#verification-inserted mjx-merror').count()
                row['browser'] = browser.version
                results.append(row)
                target.write_text(json.dumps(results, indent=2) + '\n')
                print(row['unit'], row['rendered'], 'expressions,', row['hidden'], 'initially hidden', flush=True)
                page.close()

bad = [row['unit'] for row in results if any(row[key] for key in (
    'pre_rendered', 'unrendered', 'raw', 'math_errors', 'errors', 'inserted_errors'
)) or row['inserted_math'] != 3]
assert not bad, bad
assert len(results) == 38, len(results)
