"""Exercise playback on the routed reader at the four required viewport widths."""
import json
from pathlib import Path
import sys

from playwright.sync_api import expect, sync_playwright

stage = Path(sys.argv[1])
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve

# Slider index advancement per timer tick. The displayed units can differ.
cases = {
    23: ('#ch23-fig', '#ch23-time', 230),
    26: ('#ch26-extra', '#ch26-extra-param', 110),
    27: ('#ch27-discount', '#ch27-time', 650),
    29: ('#ch29-fig', '#ch29-parameter', 200),
}
manifest = json.loads((stage / 'src/manifest.json').read_text())

def check(page, selector, time_selector, interval):
    stride = 1
    figure = page.locator(selector)
    slider = figure.locator(time_selector)
    output = figure.locator(f'output[for="{slider.get_attribute("id")}"]')
    for parameter in figure.locator(f'input[type=range]:not({time_selector})').all():
        parameter.press('End')
    plot = figure.get_by_role('img').first
    play = figure.get_by_role('button', name='Play', exact=True)
    pause = figure.get_by_role('button', name='Pause', exact=True)
    reset = figure.get_by_role('button', name='Reset', exact=True)
    result = figure.locator('[data-reading], [data-extra-reading]')
    step = float(slider.get_attribute('step'))
    maximum = float(slider.get_attribute('max'))

    def snapshot():
        return float(slider.input_value()), float(output.inner_text()), plot.inner_html(), result.inner_text()

    zero = snapshot()
    assert zero[:2] == (0, 0)
    expect(pause).to_be_disabled()
    play.press('Enter')
    expect(pause).to_be_focused()
    page.clock.run_for(interval)
    first = snapshot()
    assert abs(first[0] - step * stride) < 1e-9 and first[1] > 0
    pause.press('Space')
    expect(play).to_be_focused()
    page.clock.run_for(interval * 2)
    assert snapshot() == first
    play.press('Space')
    page.clock.run_for(interval)
    assert abs(snapshot()[0] - step * stride * 2) < 1e-9
    reset.press('Enter')
    page.clock.run_for(interval * 2)
    assert snapshot() == zero
    play.press('Enter')
    play.evaluate('el => el.click()')
    page.clock.run_for(interval)
    assert snapshot() == first
    slider.press('End')
    at_end = snapshot()
    assert at_end[0] == maximum
    expect(pause).to_be_disabled()
    play.press('Enter')
    assert snapshot() == zero
    page.clock.run_for(round(maximum / step + stride) // stride * interval)
    assert snapshot() == at_end
    expect(pause).to_be_disabled()
    play.press('Enter')
    page.clock.run_for(interval)
    page.emulate_media(reduced_motion='reduce')
    expect(play).to_be_disabled()
    expect(pause).to_be_disabled()
    stopped = snapshot()
    page.clock.run_for(interval * 2)
    assert snapshot() == stopped
    slider.press('End')
    assert snapshot() == at_end
    reset.press('Space')
    assert snapshot() == zero
    page.emulate_media(reduced_motion='no-preference')
    expect(play).to_be_enabled()

with serve(stage / 'docs') as base, sync_playwright() as playwright:
    with launch(playwright) as browser:
        for chapter in manifest['chapters']:
            if chapter['number'] in cases:
                selector, time_selector, interval = cases[chapter['number']]
                for width in (1280, 768, 390, 320):
                    page = browser.new_page(viewport={'width': width, 'height': 900})
                    errors = []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    page.clock.install(time=0)
                    page.clock.pause_at(1000)
                    assert page.goto(f"{base}/chapters/{chapter['slug']}/index.html").ok
                    check(page, selector, time_selector, interval)
                    assert not errors, errors
                    print(json.dumps(dict(figure=selector, width=width, keyboard=True, reset=True, replay=True,
                                          automatic=True, pause_resume=True, reduced_motion=True,
                                          single_loop=True, errors=errors)), flush=True)
                    page.close()
