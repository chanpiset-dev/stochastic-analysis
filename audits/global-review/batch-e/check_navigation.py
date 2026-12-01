"""Verify simulation lifecycle and routed navigation in the final reader."""
import json
from pathlib import Path
import sys

from playwright.sync_api import expect, sync_playwright

stage = Path(sys.argv[1])
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve

cases = {
    '15-classical-sdes': ('#ch15-ou', '#ch15-time', 650),
    '19-heat-equation': ('[data-lab=particles]', 'input[aria-label=Time]', 180),
}
with serve(stage / 'docs') as base, sync_playwright() as p, launch(p) as browser:
    for slug, (parent, time_selector, tick) in cases.items():
        for width in (1280, 768, 390, 320):
            page = browser.new_page(viewport={'width': width, 'height': 900})
            errors = []
            page.on('pageerror', lambda exc: errors.append(str(exc)))
            page.clock.install(time=0)
            page.clock.pause_at(1000)
            url = f'{base}/chapters/{slug}/index.html'
            assert page.goto(url).ok
            figure = page.locator(parent)
            time = figure.locator(time_selector)
            play = figure.get_by_role('button', name='Play', exact=True)
            pause = figure.get_by_role('button', name='Pause', exact=True)
            assert float(time.input_value()) == 0
            play.press('Enter')
            page.clock.run_for(tick)
            value = float(time.input_value())
            assert value > 0
            # Exercise the visibility listener deterministically without conflating it
            # with OS tab-background behavior or physical-device validation.
            page.evaluate("""() => {
                Object.defineProperty(document, 'hidden', {configurable: true, value: true});
                document.dispatchEvent(new Event('visibilitychange'));
                delete document.hidden;
            }""")
            expect(pause).to_be_disabled()
            page.clock.run_for(2 * tick)
            assert float(time.input_value()) == value
            play.press('Enter')
            page.clock.run_for(tick)
            assert float(time.input_value()) > value
            page.get_by_role('link', name='Book contents').press('Enter')
            assert page.url == f'{base}/index.html'
            page.locator(f'a[href*="{slug}"]').press('Enter')
            assert page.url == url
            assert float(time.input_value()) == 0
            expect(pause).to_be_disabled()
            page.clock.run_for(2 * tick)
            assert float(time.input_value()) == 0
            assert not errors, errors
            print(json.dumps(dict(chapter=slug, width=width, keyboard_navigation=True,
                                  visibility_event_paused=True, revisit_at_zero=True,
                                  timer_inactive_after_revisit=True)), flush=True)
            page.close()
