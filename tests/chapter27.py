"""Check discounting under the reference model and the time-zero state."""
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
        assert page.goto(f"{origin}/chapters/27-market-models/").ok
        rate = page.locator("#ch27-rate")
        time = page.locator("#ch27-time")
        reading = page.locator("#ch27-discount [data-reading]")
        assert time.input_value() == "0"
        for r in (0, 0.15, 0.25, 0.5):
            rate.fill(str(r))
            for quarter in (0, 1, 3, 4):
                time.fill(str(quarter))
                t = quarter/4
                raw, account, discounted = [float(reading.get_attribute(key))
                                           for key in ("data-raw-mean", "data-account", "data-discount-mean")]
                assert math.isclose(raw, math.exp(0.25*t))
                assert math.isclose(account, math.exp(r*t))
                assert math.isclose(discounted, math.exp((0.25-r)*t))
                assert math.isclose(raw, account*discounted)
        time.focus()
        time.press("Home")
        assert reading.get_attribute("data-discount-mean") == "1"
        assert not errors, errors
        page.close()
    browser.close()
print("Chapter 27 exact discount identity and keyboard checks passed at four widths")
