"""Targeted browser supplement for the Chapter 19 and 27 G4 evidence."""
import json
import math
import re
from pathlib import Path
from statistics import NormalDist
import sys

from playwright.sync_api import sync_playwright

stage, evidence = map(Path, sys.argv[1:3])
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve

WIDTHS = (1280, 768, 390, 320)


def rounded(actual, expected, places):
    assert math.isclose(float(actual), expected, abs_tol=0.5 * 10**-places + 1e-12), (actual, expected)


def range_control(lab, name):
    return lab.get_by_role('slider', name=name, exact=True)


def button(lab, name):
    return lab.get_by_role('button', name=name, exact=True)


def reading(lab):
    return lab.locator('.result').inner_text()


def check_heat(page):
    kernel, particles, smooth, mc = (page.locator(f'[data-lab={lab}]')
                                      for lab in ('kernel', 'particles', 'smooth', 'mc'))
    for lab in (kernel, particles, smooth, mc):
        time = range_control(lab, 'Time')
        assert time.input_value() == '0'
        assert button(lab, 'Pause').is_disabled()
        time.press('End')
        assert time.input_value() == '4'
        button(lab, 'Play').press('Space')
        page.wait_for_function('(el) => Number(el.value) > 0 && Number(el.value) < 4',
                               arg=time.element_handle())
        button(lab, 'Pause').press('Space')
        assert button(lab, 'Pause').is_disabled()
        button(lab, 'Reset').press('Space')
        assert time.input_value() == '0'
    assert 'unit Dirac measure' in reading(kernel)
    assert kernel.locator('[data-diffusion-value]').inner_text() == '0.5'
    for d, t in ((.2, .1), (1, 4)):
        range_control(kernel, 'Diffusion coefficient').fill(str(d))
        range_control(kernel, 'Time').fill(str(t))
        assert kernel.locator('[data-diffusion-value]').inner_text() == f'{d:.1f}'
        variance = float(re.search(r'Variance ([\d.]+)', reading(kernel))[1])
        rounded(variance, 2 * d * t, 3)
        # The serialized center vertex uses the analytic peak and adaptive axis.
        peak = 1 / math.sqrt(4 * math.pi * d * t)
        ymax = max(.5, math.ceil(10 * peak) / 10)
        curve = kernel.locator('path[vector-effect=non-scaling-stroke]').get_attribute('d')
        center = re.findall(r'[ML]([\d.]+) ([\d.]+)', curve)[150]
        rounded(center[0], 335, 2)
        rounded(center[1], 270 - 224 * peak / ymax, 2)

    def particle_path():
        return particles.locator('path[data-trajectory="0"]').get_attribute('d')

    time = range_control(particles, 'Time')
    time.fill('1')
    baseline = particle_path()
    button(particles, 'New realization').press('Space')
    assert particle_path() != baseline
    button(particles, 'Reset').press('Space')
    time.fill('1')
    assert particle_path() == baseline
    range_control(particles, 'Diffusion coefficient').press('Home')
    assert 'exact 0.800' in reading(particles)
    count = range_control(particles, 'Number of paths')
    count.press('End')
    assert particles.locator('[data-trajectory]').count() == 200
    samples = range_control(particles, 'Samples')
    samples.press('Home')
    assert count.input_value() == '50'
    assert particles.locator('[data-sample-value]').inner_text() == '50'
    assert particles.locator('[data-diffusion-value]').inner_text() == '0.2'
    show = particles.get_by_role('checkbox', name='Show paths')
    show.press('Space')
    assert particles.locator('[data-trajectory]').count() == 0
    show.press('Space')
    assert particles.locator('[data-trajectory]').count() == 50
    button(particles, 'Reset').press('Space')
    assert (time.input_value(), samples.input_value(), count.input_value(), show.is_checked()) == ('0', '200', '6', True)

    assert particles.locator('[data-sample-value]').inner_text() == '200'
    assert particles.locator('[data-diffusion-value]').inner_text() == '0.5'

    paths = smooth.locator('path[vector-effect=non-scaling-stroke]')
    assert paths.first.get_attribute('d') == paths.last.get_attribute('d')
    range_control(smooth, 'Time').press('End')
    assert 'Midpoint approximation' in reading(smooth)
    center = re.findall(r'[ML]([\d.]+) ([\d.]+)', paths.last.get_attribute('d'))[150]
    # Integrate the triangular profile against the Gaussian analytically at x=0.
    expected = math.erf(1 / math.sqrt(8)) - 2 * math.sqrt(4 / (2 * math.pi)) * (1 - math.exp(-1 / 8))
    assert abs(float(center[1]) - (270 - 224 * expected)) < .006, center

    def mc_numbers():
        return list(map(float, re.search(r'estimate ([\d.]+), exact ([\d.]+), SE (\d+\.\d+)', reading(mc)).groups()))

    estimate, exact, se = mc_numbers()
    rounded(estimate, math.exp(-.5), 5)
    assert estimate == exact and se == 0
    time = range_control(mc, 'Time')
    time.fill('1')
    estimate, exact, se = mc_numbers()
    rounded(exact, math.exp(-.25) / math.sqrt(2), 5)
    assert se > 0 and abs(estimate - exact) < 4 * se
    first_draw = reading(mc)
    range_control(mc, 'Samples').press('End')
    assert reading(mc) != first_draw
    assert mc.locator('[data-sample-value]').inner_text() == '1000'
    range_control(mc, 'Samples').fill('200')
    assert reading(mc) == first_draw
    button(mc, 'New realization').press('Space')
    assert reading(mc) != first_draw
    button(mc, 'Reset').press('Space')
    assert time.input_value() == '0'
    time.fill('1')
    assert reading(mc) == first_draw
    return {'labs': 4, 'kernel_cases': 2, 'replay': ['particles', 'mc']}


def check_discount(page):
    figure = page.locator('#ch27-discount')
    rate = range_control(figure, 'Account rate')
    time = range_control(figure, 'Time in quarter units')
    reading = figure.locator('[data-reading]')
    assert time.input_value() == '0'
    assert rate.input_value() == '0.25'
    for step in range(11):
        r = step / 20
        rate.fill(str(r))
        for quarter in range(5):
            time.fill(str(quarter))
            t = quarter / 4
            for attr, value in (('raw-mean', math.exp(.25 * t)), ('account', math.exp(r * t)),
                                ('discount-mean', math.exp((.25 - r) * t))):
                assert math.isclose(float(reading.get_attribute('data-' + attr)), value, rel_tol=1e-12)
            coordinates = figure.locator('polyline').evaluate_all(
                "curves => curves.map(n => n.getAttribute('points').split(' ').map(p => p.split(',').map(Number)))")
            for j in range(quarter * 10 + 1):
                u = j / 40
                values = [math.exp(.25 * u), math.exp((.25 - r) * u)]
                values += [math.exp((.125-r)*u + .5*math.sqrt(u)*NormalDist().inv_cdf(q))
                           for q in (.25, .75)]
                for points, value in zip(coordinates, values, strict=True):
                    x, y = points[j]
                    assert math.isclose(x, 44 + 346*u, abs_tol=1e-10)
                    assert math.isclose(y, 201 - 110*(value - .35), abs_tol=.0001)
    time.press('Home')
    assert reading.get_attribute('data-discount-mean') == '1'
    rate.press('Home')
    assert rate.input_value() == '0'
    rate.press('End')
    assert rate.input_value() == '0.5'
    assert page.reload().ok
    assert (time.input_value(), rate.input_value()) == ('0', '0.25')
    return {'states': 55, 'curves': 4}


with serve(stage / 'docs') as origin, sync_playwright() as playwright:
    with launch(playwright) as browser:
        chapters = [('19-heat-equation', check_heat), ('27-market-models', check_discount)]
        if len(sys.argv) > 3:
            chapters = [item for item in chapters if item[0].startswith(sys.argv[3] + '-')]
        for slug, check in chapters:
            rows = []
            for width in WIDTHS:
                page = browser.new_page(viewport={'width': width, 'height': 950})
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error'
                        and not msg.location.get('url', '').endswith('/favicon.ico') else None)
                assert page.goto(f'{origin}/chapters/{slug}/').ok
                result = check(page)
                if slug.startswith('19-'):
                    page.evaluate('MathJax.startup.promise')
                    page.wait_for_function("typeof window.renderExpandedMath === 'function'")
                    page.locator('main details').evaluate_all('nodes => nodes.forEach(d => d.open = true)')
                    page.evaluate('window.renderExpandedMath()')
                    unrendered = page.locator('main :is(.inline-math,.display-math,.math-block):not(:has(mjx-container))')
                    assert unrendered.count() == 0
                    assert page.locator('mjx-merror').count() == 0
                    result['expanded_math'] = page.locator('main mjx-container').count()
                    page.locator('[data-lab=particles] .plot').screenshot(
                        path=str(evidence / f'19-particle-{width}.png'), animations='disabled')
                else:
                    figure = page.locator('#ch27-discount')
                    range_control(figure, 'Time in quarter units').press('End')
                    figure.screenshot(path=str(evidence / f'27-discount-{width}.png'), animations='disabled')
                assert page.evaluate('document.documentElement.scrollWidth') <= width
                assert not errors, errors
                result.update(width=width, browser=browser.version, errors=errors)
                rows.append(result)
                print(slug, result, flush=True)
                page.close()
            (evidence / f'{slug[:2]}-controls.json').write_text(json.dumps(rows, indent=2) + '\n')
