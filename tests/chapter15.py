"""Check the exact Ornstein–Uhlenbeck moments and time reset."""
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
        assert page.goto(f"{origin}/chapters/15-classical-sdes/").ok
        time = page.locator("#ch15-time")
        rate = page.locator("#ch15-rate")
        reading = page.locator("#ch15-ou [data-reading]")
        paths = page.locator("#ch15-ou svg polyline")
        assert paths.count() == 7
        assert time.input_value() == "0"
        for theta in (0.25, 0.5, 1, 2):
            rate.fill(str(theta))
            for quarter in (0, 1, 2, 4):
                time.fill(str(quarter))
                t = quarter / 4
                mean = float(reading.get_attribute("data-mean"))
                variance = float(reading.get_attribute("data-variance"))
                assert math.isclose(mean, 1.75 * math.exp(-theta * t), abs_tol=1e-12)
                assert math.isclose(variance, (1 - math.exp(-2 * theta * t)) / (2 * theta), abs_tol=1e-12)
                assert len(paths.first.get_attribute("points").split()) == 48 * t + 1
        time.focus()
        time.press("Home")
        assert reading.get_attribute("data-mean") == "1.75"
        assert reading.get_attribute("data-variance") == "0"
        assert not errors, errors
        page.close()
    browser.close()
print("Chapter 15 exact OU mean, variance, paths and keyboard checks passed at four widths")
