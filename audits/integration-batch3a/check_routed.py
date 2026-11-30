"""Check Chapters 23 and 24 through the production reader and the actual SVGs."""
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


def check_23(page):
    fig = page.locator('#ch23-fig')
    theta = fig.locator('#ch23-parameter')
    time = fig.locator('#ch23-time')
    reading = fig.locator('[data-reading]')
    for i in range(1, 9):
        heat = i / 4
        theta.fill(str(heat))
        for j in range(21):
            t = j / 4
            time.fill(str(t))
            m = 2 * math.exp(-t)
            v = heat + (1-heat) * math.exp(-2*t)
            for field, value in (('mean', m), ('variance', v), ('benchmark', density(0, 0, heat))):
                close(reading.get_attribute('data-'+field), value)
            for index, (mean, var) in enumerate(((m, v), (0, heat))):
                curve = points(fig, index)
                assert len(curve) == 201
                for j, (px, py) in enumerate(curve):
                    x = -5 + j/20
                    close(px, 65+53*(x+5))
                    close(py, 265-210*density(x, mean, var))
    time.press('Home')
    close(reading.get_attribute('data-mean'), 2)
    close(reading.get_attribute('data-variance'), 1)
    return dict(states=168)


def escape_references():
    from scipy.integrate import quad

    def mean_time(diffusivity):
        left, start, right = -math.sqrt(2), -1, 0
        def potential(x):
            return (x*x-1)**2
        def scale(a, b):
            return quad(lambda y: math.exp(potential(y)/diffusivity), a, b,
                        epsabs=1e-10, epsrel=1e-10)[0]
        total = scale(left, right)
        from_left, from_right = scale(left, start), scale(start, right)
        def speed(x):
            return math.exp(-potential(x)/diffusivity)/diffusivity
        low = quad(lambda y: scale(left, y)*from_right*speed(y)/total, left, start)[0]
        high = quad(lambda y: from_left*scale(y, right)*speed(y)/total, start, right)[0]
        return low+high
    return {round(i/20, 2): mean_time(i/20) for i in range(2, 21)}


def check_24(page, refs):
    fig = page.locator('#ch24-fig')
    control = fig.locator('input')
    for i in range(1, 9):
        diffusivity = i / 4
        control.fill(f'{diffusivity:g}')
        close(fig.locator('[data-reading]').get_attribute('data-benchmark'), 1/(2*diffusivity))
        curve = points(fig, 0)
        assert len(curve) == 201
        for j, (px, py) in enumerate(curve):
            x = -1 + j/100
            close(px, 65+265*(x+1))
            close(py, 265-105*(1-x*x)/(2*diffusivity))
    well = page.locator('#ch24-extra')
    control = well.locator('input')
    errors = []
    for diffusivity, expected in refs.items():
        control.fill(f'{diffusivity:g}')
        actual = float(well.locator('[data-extra-reading]').get_attribute('data-benchmark'))
        close(actual, expected, rel=3e-3)
        errors.append(abs(actual-expected)/expected)
    curve = points(well, 0)
    assert len(curve) == 201
    for j, (px, py) in enumerate(curve):
        x = -math.sqrt(2)*(1-j/200)
        close(px, 65+530*j/200)
        close(py, 265-210*(x*x-1)**2)
    return dict(flat_states=8, double_well_states=len(refs), max_exit_relative_error=max(errors))


slugs = {23: '23-statistical-physics', 24: '24-random-transitions'}
refs = escape_references() if chapter == 24 else {}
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
        result = check_23(page) if chapter == 23 else check_24(page, refs)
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
