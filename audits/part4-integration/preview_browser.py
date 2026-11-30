"""Check the exact preview source, navigation, figures and MathJax in Chromium."""
import json
import math
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tests'))
from browser import launch, serve


def check_figure(page, chapter):
    if chapter == 18:
        page.locator('#ch18-first').press('End')
        assert float(page.locator('#ch18-semigroup [data-reading]').get_attribute('data-variance')) == 1.25
        page.locator('#ch18-first').press('Home')
        assert float(page.locator('#ch18-semigroup [data-reading]').get_attribute('data-variance')) == 0.25
    elif chapter == 19:
        figure = page.locator('[data-lab=particles]')
        time = figure.get_by_role('slider', name='Time')
        figure.get_by_role('button', name='Play', exact=True).press('Space')
        page.wait_for_function('(el) => +el.value > 0', arg=time.element_handle())
        figure.get_by_role('button', name='Pause', exact=True).press('Space')
        assert figure.locator('[data-trajectory]').count() == 6
        figure.get_by_role('button', name='Reset', exact=True).press('Space')
        assert time.input_value() == '0'
        assert not figure.locator('[data-trajectory]').count()
    elif chapter == 20:
        figure = page.locator('#ch20-fig-current')
        time = figure.locator('#ch20-current-time')
        time.press('End')
        figure.get_by_role('button', name='Play', exact=True).press('Space')
        page.wait_for_function('(el) => +el.value > 0 && +el.value < 4', arg=time.element_handle())
        figure.get_by_role('button', name='Reset time').press('Space')
        assert float(time.input_value()) == 0
        assert float(figure.locator('[data-reading]').get_attribute('data-mass')) > 0
    elif chapter == 21:
        page.locator('#ch21-position').fill('0.5')
        reading = page.locator('#ch21-fig-exit [data-reading]')
        assert float(reading.get_attribute('data-right')) == 0.5
        assert math.isclose(float(reading.get_attribute('data-mean')), 0.125)
    elif chapter == 22:
        page.locator('#ch22-potential').press('Home')
        page.locator('#ch22-horizon').press('End')
        assert float(page.locator('#ch22-fig-potential [data-reading]').get_attribute('data-total')) == 3


def check(base, revision, evidence):
    evidence.mkdir(parents=True, exist_ok=True)
    rows = []
    with sync_playwright() as playwright:
        with launch(playwright) as browser:
            for width in (1280, 768, 390, 320):
                page = browser.new_page(viewport={'width': width, 'height': 950},
                                        reduced_motion='no-preference')
                errors = []
                page.on('pageerror', lambda err: errors.append(str(err)))
                page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error'
                        and not msg.location.get('url', '').endswith('/favicon.ico') else None)
                marker = page.request.get(f'{base}/source-revision.txt', timeout=15000)
                assert marker.ok and marker.text().strip() == revision, (marker.status, marker.text()[:160])
                for n in range(18, 23):
                    response = page.goto(f'{base}/', wait_until='domcontentloaded')
                    assert response and response.ok
                    page.get_by_role('link', name=f'Chapter {n}:', exact=False).click()
                    assert page.url.startswith(f'{base}/chapters/{n}-'), page.url
                    page.wait_for_function("typeof window.renderExpandedMath === 'function'")
                    page.locator('main details').evaluate_all('nodes => nodes.forEach(d => d.open = true)')
                    page.evaluate('window.renderExpandedMath()')
                    assert not page.locator('main :is(.inline-math,.display-math,.math-block):not(:has(mjx-container))').count()
                    assert not page.locator('mjx-merror').count()
                    math_count = page.locator('main mjx-container').count()
                    assert math_count > 0
                    check_figure(page, n)
                    assert page.evaluate('document.documentElement.scrollWidth') <= width + 1
                    assert not errors, errors
                    if width in (1280, 390):
                        page.locator('main :is(figure,[data-lab])').first.screenshot(
                            path=evidence / f'chapter-{n}-{width}.png', animations='disabled')
                    rows.append(dict(chapter=n, width=width, url=page.url, expanded_math=math_count,
                                     chromium=browser.version, errors=[]))
                    print(rows[-1], flush=True)
                page.close()
    (evidence / 'results.json').write_text(json.dumps(dict(source=revision, base=base, pages=rows), indent=2) + '\n')


if __name__ == '__main__':
    target, revision, evidence_path = sys.argv[1:]
    if target.startswith('https://'):
        check(target.rstrip('/'), revision, Path(evidence_path))
    else:
        with serve(Path(target)) as local_url:
            check(local_url, revision, Path(evidence_path))
