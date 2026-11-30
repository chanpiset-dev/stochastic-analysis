"""Validate playback states on the generated reader with a controlled browser clock."""
import json
from pathlib import Path
import sys

from playwright.sync_api import expect, sync_playwright

stage = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(stage / "tests"))
from browser import launch, serve

figures = {
    6: ("ch06-walk", "ch06-horizon", 260, 1),
    7: ("ch07-scaling", "ch07-time", 90, 2),
    9: ("ch09-variation", "ch09-horizon", 650, 1),
    10: ("ch10-first-passage", "ch10-time", 100, 2),
}
manifest = json.loads((stage / "src/manifest.json").read_text())
with serve(stage / "docs") as base, sync_playwright() as playwright:
    with launch(playwright) as browser:
        for chapter in manifest["chapters"]:
            if chapter["number"] not in figures:
                continue
            figure_id, slider_id, interval, stride = figures[chapter["number"]]
            for width in (1280, 768, 390, 320):
                page = browser.new_page(viewport={"width": width, "height": 900})
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.clock.install(time=0)
                page.clock.pause_at(1000)
                assert page.goto(f"{base}/chapters/{chapter['slug']}/index.html").ok
                figure = page.locator(f"#{figure_id}")
                group = figure.get_by_role("group", name="Time playback")
                play = group.get_by_role("button", name="Play")
                pause = group.get_by_role("button", name="Pause")
                reset = group.get_by_role("button", name="Reset")
                slider = figure.locator(f"#{slider_id}")
                output = figure.locator(f'output[for="{slider_id}"]')
                chart = figure.locator(":scope > svg")
                reading = figure.locator("[data-reading]")

                def snapshot():
                    return (slider.input_value(), output.inner_text(), chart.inner_html(),
                            reading.inner_text())

                origin = snapshot()
                assert origin[0] == "0" and float(origin[1]) == 0
                expect(play).to_be_enabled()
                expect(pause).to_be_disabled()

                play.press("Enter")
                expect(pause).to_be_focused()
                expect(play).to_be_disabled()
                page.clock.run_for(interval)
                first = snapshot()
                assert first[0] == str(stride) and float(first[1]) > 0
                pause.press("Space")
                expect(play).to_be_focused()
                page.clock.run_for(interval * 2)
                assert snapshot() == first

                play.press("Space")
                page.clock.run_for(interval)
                assert slider.input_value() == str(stride * 2)
                reset.press("Enter")
                page.clock.run_for(interval * 2)
                assert snapshot() == origin
                expect(pause).to_be_disabled()

                play.press("Enter")
                play.evaluate("element => element.click()")
                page.clock.run_for(interval)
                assert snapshot() == first
                slider.press("End")
                final = snapshot()
                expect(play).to_be_enabled()
                expect(pause).to_be_disabled()
                page.clock.run_for(interval)
                assert final == snapshot()
                play.press("Enter")
                assert snapshot() == origin

                final_input = int(slider.get_attribute("max"))
                page.clock.run_for(interval * ((final_input + stride - 1) // stride))
                assert snapshot() == final
                expect(pause).to_be_disabled()
                play.press("Enter")
                page.clock.run_for(interval)
                page.emulate_media(reduced_motion="reduce")
                expect(play).to_be_disabled()
                expect(pause).to_be_disabled()
                assert figure.get_by_text("Automatic playback is off", exact=False).is_visible()
                stopped = snapshot()
                page.clock.run_for(interval * 2)
                assert snapshot() == stopped
                slider.press("End")
                assert snapshot() == final
                reset.press("Space")
                assert snapshot() == origin
                page.emulate_media(reduced_motion="no-preference")
                expect(play).to_be_enabled()
                assert not errors, errors
                print(json.dumps(dict(figure=figure_id, width=width, keyboard=True, automatic=True,
                                      paused=True, resumed=True, reset=True, single_tick=True,
                                      replay=True, end=True, reduced_motion=True, errors=errors)), flush=True)
                page.close()
