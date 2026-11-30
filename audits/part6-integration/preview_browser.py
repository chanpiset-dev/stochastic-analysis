"""Check the exact preview source, navigation, figures and MathJax in Chromium."""
import json
import math
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tests'))
from browser import launch, serve

FIGURES = {27: 'ch27-discount', **{n: f'ch{n}-fig' for n in range(28, 31)}}
WIDTHS = (1280, 768, 390, 320)


def expected_math(chapter):
    import html
    import re

    source = (ROOT / f'src/chapters/{chapter}.html').read_text()
    return len(re.findall(r'\\\(.*?\\\)|\\\[.*?\\\]', html.unescape(source), re.S))


def benchmark_value(readout, attr, expected, tolerance=1e-12):
    actual = float(readout.get_attribute('data-' + attr))
    assert math.isclose(actual, expected, rel_tol=0, abs_tol=tolerance), (attr, actual, expected)
    assert readout.inner_text().strip()
    return actual


def check_figure(figure, chapter):
    readout = figure.locator('[data-reading]')
    sliders = figure.get_by_role('slider')
    controls = sliders.all()
    assert len(controls) == (2 if chapter == 27 else 1)
    assert figure.get_by_role('img').get_attribute('aria-label')
    defaults = [slider.input_value() for slider in controls]
    assert [float(v) for v in defaults] == ([0, .25] if chapter == 27 else [0])
    outputs = []
    for slider in controls:
        control_id = slider.get_attribute('id')
        assert figure.locator(f'label[for="{control_id}"]').inner_text().strip()
        outputs.append(figure.locator(f'output[for="{control_id}"]'))
        for key, endpoint in (('Home', 'min'), ('End', 'max')):
            slider.press(key)
            assert float(slider.input_value()) == float(slider.get_attribute(endpoint))
    values = []

    def record():
        parameter = float(controls[0].input_value())
        if chapter == 27:
            elapsed = parameter / 4
            rate = float(controls[1].input_value())
            assert math.isclose(float(outputs[0].inner_text()), elapsed)
            assert math.isclose(float(outputs[1].inner_text()), rate)
            values.append(dict(elapsed=elapsed, rate=rate,
                               raw_mean=benchmark_value(readout, 'raw-mean', math.exp(.25 * elapsed)),
                               account=benchmark_value(readout, 'account', math.exp(rate * elapsed)),
                               discount_mean=benchmark_value(readout, 'discount-mean', math.exp((.25 - rate) * elapsed))))
            assert figure.locator('svg polyline').count() == 4
        else:
            assert math.isclose(float(outputs[0].inner_text()), parameter)
            row = dict(parameter=parameter)
            if chapter == 28:
                row['cost'] = benchmark_value(readout, 'cost', parameter / 2)
                row['residual'] = benchmark_value(readout, 'benchmark', 0)
                for color in ('#236b9b', '#a7482a'):
                    bars = figure.locator(f'svg line[stroke="{color}"]').all()
                    assert len(bars) == 2
                    assert [float(bar.get_attribute('y2')) for bar in bars] == [220, 220 - 45 * parameter]
            elif chapter == 29:
                analytic = math.exp(.26 * parameter)
                expected_residual = analytic * (.26 - math.sinh(.00026) / .001)
                row['value'] = benchmark_value(readout, 'value', analytic)
                row['finite_difference_residual'] = benchmark_value(readout, 'benchmark', expected_residual, 2e-10)
                assert figure.locator('svg polyline').count() == 2
            else:
                row['envelope'] = benchmark_value(readout, 'benchmark', max(parameter, 1))
                action = 'Tie: either action' if parameter == 1 else 'Contact: stop' if parameter > 1 else 'Continue'
                assert readout.inner_text().endswith(action)
                assert figure.locator('svg polyline').count() == 3
            values.append(row)

    record()
    if chapter == 30:
        for _ in range(20):
            controls[0].press('ArrowLeft')
        assert float(controls[0].input_value()) == 1
        record()
    controls[0].press('Home')
    record()
    return dict(defaults=defaults, benchmarks=values)


def check_proofs(page, chapter):
    details = page.locator('main details').all()
    assert details
    for detail in details:
        body = detail.locator(':scope > :not(summary)').first
        assert detail.get_attribute('open') is None and not body.is_visible()
        detail.locator('summary').press('Enter')
        assert detail.get_attribute('open') is not None and body.is_visible()
    page.evaluate('window.renderExpandedMath()')
    assert not page.locator('main :is(.inline-math,.display-math,.math-block):not(:has(mjx-container))').count()
    assert not page.locator('mjx-merror').count()
    count = page.locator('main mjx-container').count()
    assert count == expected_math(chapter), (chapter, count, expected_math(chapter))
    raw = page.locator('main').evaluate(r"""main => {
        const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
        const raw = [];
        while (walker.nextNode()) {
            const node = walker.currentNode;
            if (!node.parentElement.closest('mjx-container, script, style')
                && /\\[()[\]]/.test(node.data)) raw.push(node.data.trim());
        }
        return raw;
    }""")
    assert not raw, raw
    assert page.evaluate('document.documentElement.scrollWidth') <= page.viewport_size['width'] + 1
    for detail in details:
        detail.locator('summary').press('Enter')
        assert detail.get_attribute('open') is None
        assert not detail.locator(':scope > :not(summary)').first.is_visible()
    return len(details), count


def check(base, revision, evidence):
    evidence.mkdir(parents=True, exist_ok=True)
    rows = []
    with sync_playwright() as playwright:
        with launch(playwright) as browser:
            for width in WIDTHS:
                page = browser.new_page(viewport={'width': width, 'height': 950},
                                        reduced_motion='no-preference')
                errors = []
                page.on('pageerror', lambda err: errors.append(str(err)))
                page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error'
                        and not msg.location.get('url', '').endswith('/favicon.ico') else None)
                marker = page.request.get(f'{base}/source-revision.txt', timeout=15000)
                assert marker.ok and marker.text().strip() == revision, (marker.status, marker.text()[:160])
                for n in FIGURES:
                    response = page.goto(f'{base}/', wait_until='domcontentloaded')
                    assert response and response.ok
                    page.get_by_role('link', name=f'Chapter {n}:', exact=False).click()
                    assert page.url.startswith(f'{base}/chapters/{n}-'), page.url
                    page.wait_for_function("typeof window.renderExpandedMath === 'function'")
                    details, math_count = check_proofs(page, n)
                    figure = page.locator(f'#{FIGURES[n]}')
                    result = check_figure(figure, n)
                    if width in (1280, 390):
                        figure.get_by_role('slider').first.press('End')
                        figure.screenshot(path=evidence / f'chapter-{n}-{width}.png', animations='disabled')
                    assert page.evaluate('document.documentElement.scrollWidth') <= width + 1
                    page.reload(wait_until='domcontentloaded')
                    assert [slider.input_value() for slider in figure.get_by_role('slider').all()] == result['defaults']
                    assert page.evaluate('document.documentElement.scrollWidth') <= width + 1
                    assert not errors, errors
                    rows.append(dict(chapter=n, width=width, url=page.url, expanded_math=math_count,
                                     expanded_and_recollapsed=details, chromium=browser.version,
                                     errors=[], raw_tex=[], figure=result))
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
