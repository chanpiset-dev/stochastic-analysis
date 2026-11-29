"""Verify the analytic arcsine CDF at endpoints and exact interior points."""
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
        assert page.goto(f"{origin}/appendices/f-advanced-brownian-motion/").ok
        control = page.locator("#appf-threshold")
        reading = page.locator("#appf-arcsine [data-reading]")
        assert control.input_value() == "0"
        for value, expected in ((0, 0), (25, 1/3), (50, .5), (75, 2/3), (100, 1)):
            control.fill(str(value))
            assert math.isclose(float(reading.get_attribute("data-probability")), expected, abs_tol=1e-12)
        control.focus()
        control.press("Home")
        assert control.input_value() == "0"
        assert reading.get_attribute("data-probability") == "0"
        assert not errors, errors
        page.close()
    browser.close()
print("Appendix F exact arcsine CDF and keyboard checks passed at four widths")
