"""Supplement the Chapter 20–22 unit checks on the actual generated reader."""
import json
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

stage, evidence = map(Path, sys.argv[1:3])
number = int(sys.argv[3])
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve

slugs = {20: '20-kolmogorov-equations', 21: '21-elliptic-boundary', 22: '22-feynman-kac'}


def check_playback(page):
    current = page.locator('#ch20-fig-current')
    time = current.locator('#ch20-current-time')
    play = current.locator('[data-action=play]')
    reset = current.locator('[data-action=reset]')
    read_time = time.element_handle()
    assert time.input_value() == '0'
    time.press('End')
    assert time.input_value() == '4'
    play.press('Space')
    page.wait_for_function('(el) => +el.value > 0 && +el.value < 4', arg=read_time)
    assert play.inner_text() == 'Pause'
    play.press('Space')
    assert play.inner_text() == 'Play'
    time.fill('3.95')
    play.press('Space')
    page.wait_for_function('(el) => +el.value === 4', arg=read_time)
    assert play.inner_text() == 'Play'
    play.press('Space')
    reset.press('Space')
    assert time.input_value() == '0'
    assert play.inner_text() == 'Play'
    assert current.locator('[data-reading]').get_attribute('data-q') == '2.000000'
    play.press('Space')
    page.emulate_media(reduced_motion='reduce')
    play.wait_for()
    page.wait_for_function('(el) => el.disabled', arg=play.element_handle())
    reset.press('Space')
    assert time.input_value() == '0'
    assert play.inner_text() == 'Playback off (reduced motion)'
    assert play.is_disabled()
    time.press('End')
    assert time.input_value() == '4'
    page.emulate_media(reduced_motion='no-preference')
    page.wait_for_function('(el) => !el.disabled', arg=play.element_handle())
    reset.press('Space')
    dual = page.locator('#ch20-fig-duality')
    dual.locator('#ch20-dual-time').press('End')
    dual.locator('[data-action=reset]').press('Space')
    assert dual.locator('#ch20-dual-time').input_value() == '0'


rows = []
with serve(stage / 'docs') as base, sync_playwright() as playwright:
    with launch(playwright) as browser:
        for width in (1280, 768, 390, 320):
            page = browser.new_page(viewport={'width': width, 'height': 950}, reduced_motion='no-preference')
            errors = []
            page.on('pageerror', lambda err: errors.append(str(err)))
            page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error'
                    and not msg.location.get('url', '').endswith('/favicon.ico') else None)
            assert page.goto(f'{base}/chapters/{slugs[number]}/').ok
            page.evaluate('MathJax.startup.promise')
            page.wait_for_function("typeof window.renderExpandedMath === 'function'")
            page.locator('main details').evaluate_all('nodes => nodes.forEach(d => d.open = true)')
            page.evaluate('window.renderExpandedMath()')
            assert not page.locator('main :is(.inline-math,.display-math,.math-block):not(:has(mjx-container))').count()
            assert not page.locator('mjx-merror').count()
            count = page.locator('main mjx-container').count()
            assert count > 0
            if number == 20:
                check_playback(page)
            controls = page.locator('main figure input[type=range]')
            for control in controls.all():
                name = control.get_attribute('id')
                output = page.locator(f'output[for="{name}"]')
                assert page.locator(f'label[for="{name}"]').count() == 1
                for key, attr in (('Home', 'min'), ('End', 'max')):
                    control.press(key)
                    assert float(control.input_value()) == float(control.get_attribute(attr))
                    assert float(output.inner_text()) == float(control.input_value())
            assert page.evaluate('document.documentElement.scrollWidth') <= width
            assert not errors, errors
            result = dict(width=width, expanded_math=count, keyboard_sliders=controls.count(),
                          playback=number == 20, browser=browser.version, errors=errors)
            rows.append(result)
            print(f'Chapter {number}: {result}', flush=True)
            page.close()
(evidence / f'ch{number}-routed.json').write_text(json.dumps(rows, indent=2) + '\n')
