"""Check exact coupled separation, second moment and controls."""
import math
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]

with serve(ROOT / "docs") as origin, sync_playwright() as playwright:
    browser = launch(playwright)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(f"{origin}/chapters/14-sde-theory/").ok
        rate = page.locator("#ch14-rate")
        time = page.locator("#ch14-time")
        reading = page.locator("#ch14-synchronous [data-reading]")
        assert time.input_value() == "0"
        for a in (0.125, 0.5, 1.0, 2.0):
            rate.fill(str(a))
            for quarter in (0, 1, 3, 4):
                time.fill(str(quarter))
                first, second, moment, bound = (
                    float(reading.get_attribute(f"data-{key}"))
                    for key in ("first", "second", "moment", "bound")
                )
                elapsed = quarter / 4
                decay = math.exp(-a * elapsed)
                assert math.isclose(first - second, 2.5 * decay, abs_tol=1e-12)
                expected = 2.25 * decay**2 + (1 - decay**2) / (2 * a)
                assert math.isclose(moment, expected, abs_tol=1e-12)
                assert bound == max(2.25, 1 / (2 * a))
                assert moment <= bound + 1e-12
        time.focus()
        time.press("Home")
        assert time.input_value() == "0"
        assert reading.get_attribute("data-first") == "1.5"
        assert reading.get_attribute("data-second") == "-1"
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 14 exact coupling, moment bound and keyboard checks passed at four widths")
