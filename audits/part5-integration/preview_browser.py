"""Check the exact preview source, navigation, figures and MathJax in Chromium."""
import json
import math
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tests'))
from browser import launch, serve

DOUBLE_WELL = {0.1: 1096.8067683608342, 1.0: 0.28373034836131167}


def check_figure(figure, chapter, suffix):
    readout = figure.locator('[data-reading], [data-extra-reading]')
    sliders = figure.get_by_role('slider')
    originals = [slider.input_value() for slider in sliders.all()]
    assert len(originals) == (2 if chapter == 23 else 1)
    for slider in sliders.all():
        control_id = slider.get_attribute('id')
        assert figure.locator(f'label[for="{control_id}"]').inner_text().strip()
        assert figure.locator(f'output[for="{control_id}"]').inner_text().strip()
    assert figure.get_by_role('img').get_attribute('aria-label')
    control = sliders.first
    attr = 'data-variance' if chapter == 23 else 'data-benchmark'
    benchmark = []
    for key in ('Home', 'End'):
        control.press(key)
        value = float(control.input_value())
        assert value == float(control.get_attribute('min' if key == 'Home' else 'max'))
        if chapter == 23:
            time = sliders.nth(1)
            time.press('End')
            t = float(time.input_value())
            assert t == 5
            expected = value + (1 - value)*math.exp(-2*t)
        elif chapter == 24 and suffix == 'extra':
            # Independent adaptive-quadrature references from the Batch 3A check.
            expected = DOUBLE_WELL[value]
        elif chapter == 24:
            expected = 1/(2*value)
        elif chapter == 25:
            expected = math.expm1(2*value**2) if suffix == 'fig' else math.exp(-1/(4*value))
        else:
            expected = math.exp((-4 if suffix == 'fig' else -0.5)*value)
        actual = float(readout.get_attribute(attr))
        tolerance = 0.003 if chapter == 24 and suffix == 'extra' else 1e-12
        assert math.isclose(actual, expected, rel_tol=tolerance, abs_tol=1e-14), (
            chapter, suffix, value, actual, expected)
        benchmark.append(dict(parameter=value, actual=actual, expected=expected))
    if chapter == 23:
        sliders.nth(1).press('Home')
        assert float(readout.get_attribute(attr)) == 1
    return dict(defaults=originals, benchmark=benchmark)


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
                for n in range(23, 27):
                    response = page.goto(f'{base}/', wait_until='domcontentloaded')
                    assert response and response.ok
                    page.get_by_role('link', name=f'Chapter {n}:', exact=False).click()
                    assert page.url.startswith(f'{base}/chapters/{n}-'), page.url
                    page.wait_for_function("typeof window.renderExpandedMath === 'function'")
                    page.locator('main details').evaluate_all('nodes => nodes.forEach(d => d.open = true)')
                    page.evaluate('window.renderExpandedMath()')
                    assert not page.locator('main :is(.inline-math,.display-math,.math-block):not(:has(mjx-container))').count()
                    assert not page.locator('mjx-merror').count()
                    raw_tex = page.locator('main').evaluate(r'''main => {
                        const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
                        const raw = [];
                        while (walker.nextNode()) {
                            const node = walker.currentNode;
                            if (!node.parentElement.closest('mjx-container, script, style')
                                && /\\[()[\]]/.test(node.data)) raw.push(node.data.trim());
                        }
                        return raw;
                    }''')
                    assert not raw_tex, raw_tex
                    math_count = page.locator('main mjx-container').count()
                    assert math_count > 0
                    figures = {}
                    for suffix in (('fig',) if n == 23 else ('fig', 'extra')):
                        figure = page.locator(f'#ch{n}-{suffix}')
                        figures[suffix] = check_figure(figure, n, suffix)
                        if width in (1280, 390):
                            figure.screenshot(
                                path=evidence / f'chapter-{n}-{suffix}-{width}.png',
                                animations='disabled')
                    assert page.evaluate('document.documentElement.scrollWidth') <= width + 1
                    page.reload(wait_until='domcontentloaded')
                    for suffix, result in figures.items():
                        sliders = page.locator(f'#ch{n}-{suffix}').get_by_role('slider')
                        assert [slider.input_value() for slider in sliders.all()] == result['defaults']
                    assert page.evaluate('document.documentElement.scrollWidth') <= width + 1
                    assert not errors, errors
                    rows.append(dict(chapter=n, width=width, url=page.url, expanded_math=math_count,
                                     chromium=browser.version, errors=[], raw_tex=raw_tex, figures=figures))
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
