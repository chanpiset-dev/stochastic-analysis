"""Check Chapters 25 and 26 through the production reader and the actual SVGs."""
import json
import math
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

stage, evidence = map(Path, sys.argv[1:3])
chapter = int(sys.argv[3])
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve


def points(figure, index):
    values = figure.locator('polyline').nth(index).get_attribute('points').split()
    return [tuple(map(float, pair.split(','))) for pair in values]


def close(actual, expected, rel=1e-12, absolute=1e-11):
    assert math.isclose(float(actual), expected, rel_tol=rel, abs_tol=absolute), (actual, expected)


def density(x, mean, var):
    return math.exp(-(x - mean)**2 / (2 * var)) / math.sqrt(2 * math.pi * var)


def model(chapter, figure):
    if chapter == 25 and figure == 0:
        return 0, 2, 7.5, lambda p, t: math.expm1(p*p*t), lambda p: math.expm1(2*p*p)
    if chapter == 25:
        return 0, 4, 1, lambda p, t: math.exp(-1/(p*t)) if t else 0, lambda p: math.exp(-1/(4*p))
    if figure == 0:
        return 0, 4, 1, lambda p, t: math.exp(-p*t), lambda p: math.exp(-4*p)
    return -8, 16, .4, lambda t, x: math.exp(-t/2)*density(x,t,1+2*t), lambda t: math.exp(-t/2)


def check_curves(page, chapter):
    states = 0
    max_error = 0
    for index, figure in enumerate(page.locator('main figure').all()):
        low, high, scale, curve, benchmark = model(chapter, index)
        control = figure.locator('input[type=range]')
        minimum, maximum, step = (float(control.get_attribute(key)) for key in ('min','max','step'))
        count = round((maximum-minimum)/step) + 1
        reading = figure.locator('[data-benchmark]')
        for i in range(count):
            parameter = minimum+i*step
            control.fill(f'{parameter:g}')
            actual = float(reading.get_attribute('data-benchmark'))
            expected = benchmark(parameter)
            close(actual, expected)
            max_error = max(max_error, abs(actual-expected))
            sampled = points(figure, 0)
            assert len(sampled) == 201
            for j, (px, py) in enumerate(sampled):
                x = low+(high-low)*j/200
                close(px, 65+530*j/200)
                close(py, 265-210*curve(parameter,x)/scale)
        states += count
        assert figure.get_by_role('img').get_attribute('aria-label')
        assert reading.get_attribute('role') == 'status'
    return dict(states=states, max_readout_absolute_error=max_error)


slugs = {25: '25-population-biology', 26: '26-biological-transport'}
rows = []
with serve(stage / 'docs') as base, sync_playwright() as playwright, launch(playwright) as browser:
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={'width': width, 'height': 950})
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('console', lambda m: errors.append(m.text) if m.type == 'error'
                and not m.location.get('url', '').endswith('/favicon.ico') else None)
        assert page.goto(f'{base}/chapters/{slugs[chapter]}/').ok
        page.wait_for_function("typeof window.renderExpandedMath === 'function'")
        page.locator('main details').evaluate_all('nodes => nodes.forEach(n => n.open = true)')
        page.evaluate('window.renderExpandedMath()')
        assert not page.locator('main :is(.inline-math,.display-math,.math-block):not(:has(mjx-container))').count()
        assert not page.locator('mjx-merror').count()
        math_count = page.locator('main mjx-container').count()
        assert math_count > 0
        broken = page.locator('main a[href^="#"]').evaluate_all(
            'links => links.filter(a => !document.getElementById(decodeURIComponent(a.hash.slice(1)))).length')
        assert not broken
        result = check_curves(page, chapter)
        for control in page.locator('main figure input[type=range]').all():
            name = control.get_attribute('id')
            assert page.locator(f'label[for="{name}"]').count() == 1
            readout = page.locator(f'output[for="{name}"]')
            for key, bound in (('Home', 'min'), ('End', 'max')):
                control.press(key)
                assert float(control.input_value()) == float(control.get_attribute(bound))
                assert float(readout.inner_text()) == float(control.input_value())
        assert page.evaluate('document.documentElement.scrollWidth') <= width
        assert not errors, errors
        assert page.reload().ok
        for control in page.locator('main figure input[type=range]').all():
            assert control.input_value() == control.get_attribute('value')
        for figure in page.locator('main figure').all():
            figure.screenshot(path=evidence / f'{figure.get_attribute("id")}-{width}.png')
        assert not errors, errors
        result.update(width=width, expanded_math=math_count, browser=browser.version, errors=errors)
        rows.append(result)
        print(result, flush=True)
        page.close()
(evidence / f'ch{chapter}-routed.json').write_text(json.dumps(rows, indent=2) + '\n')
