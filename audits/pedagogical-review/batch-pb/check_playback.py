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
    11: [('#ch11-occupation', 650, 1)],
    12: [('#ch12-integral', 125, 2)],
    13: [('#ch13-correction', 650, 1)],
    14: [('#ch14-synchronous', 650, 1)],
    15: [('#ch15-ou', 650, 1)],
    17: [('#ch17-drift', 650, 1)],
    19: [(f'[data-lab="{name}"]', 180, 1) for name in ('kernel', 'particles', 'smooth', 'mc')],
    20: [('#ch20-fig-duality', 100, 2)],
}
manifest = json.loads((stage / 'src/manifest.json').read_text())

def check(page, selector, interval, stride):
    figure = page.locator(selector)
    slider = figure.get_by_role('slider', name='Time', exact=True) if selector.startswith('[data-lab') else figure.locator(
        'input[type=range][id*="time"],input[type=range][id*="horizon"]')
    output = figure.locator('label output') if selector.startswith('[data-lab') else figure.locator(
        f'output[for="{slider.get_attribute("id")}"]')
    plot = figure.get_by_role('img').first
    play = figure.get_by_role('button', name='Play', exact=True)
    pause = figure.get_by_role('button', name='Pause', exact=True)
    reset = figure.get_by_role('button', name='Reset', exact=True) if selector != '#ch20-fig-duality' else figure.get_by_role(
        'button', name='Reset time', exact=True)
    result = figure.locator('[data-reading], .result')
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

def check_exclusivity(page):
    current = page.locator('#ch20-fig-current')
    dual = page.locator('#ch20-fig-duality')
    old = current.locator('[data-action=play]')
    new = dual.get_by_role('button', name='Play')
    old.press('Enter')
    page.clock.run_for(90)
    assert old.inner_text() == 'Pause'
    new.press('Enter')
    assert old.inner_text() == 'Play'
    expect(dual.get_by_role('button', name='Pause')).to_be_enabled()
    old.press('Enter')
    expect(dual.get_by_role('button', name='Pause')).to_be_disabled()
    current.locator('[data-action=reset]').press('Enter')

with serve(stage / 'docs') as base, sync_playwright() as playwright:
    with launch(playwright) as browser:
        for chapter in manifest['chapters']:
            for selector, interval, stride in cases.get(chapter['number'], []):
                for width in (1280, 768, 390, 320):
                    page = browser.new_page(viewport={'width': width, 'height': 900})
                    errors = []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    page.clock.install(time=0)
                    page.clock.pause_at(1000)
                    assert page.goto(f"{base}/chapters/{chapter['slug']}/index.html").ok
                    check(page, selector, interval, stride)
                    if chapter['number'] == 20:
                        check_exclusivity(page)
                    assert not errors, errors
                    print(json.dumps(dict(figure=selector, width=width, keyboard=True, reset=True, replay=True,
                                          automatic=True, pause_resume=True, reduced_motion=True,
                                          single_loop=True, errors=errors)), flush=True)
                    page.close()
