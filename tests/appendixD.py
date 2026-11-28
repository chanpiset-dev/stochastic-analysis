"""Check heat mode boundary values and the exact decay and energy laws."""
import math
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]

with serve(ROOT / "docs") as base, sync_playwright() as p:
    browser = launch(p)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(f"{base}/appendices/d-partial-differential-equations/").ok
        time = page.locator("#d-mode-time")
        mode = page.locator("#d-mode-index")
        curve = page.locator("#d-mode svg polyline").last
        assert time.input_value() == "0"
        assert float(curve.get_attribute("data-amplitude")) == 1
        for n in (1, 2, 5):
            mode.fill(str(n))
            for t in (0, 0.25, 1):
                time.fill(str(t))
                expected = math.exp(-n * n * t)
                assert math.isclose(float(curve.get_attribute("data-amplitude")), expected, rel_tol=1e-14)
                reading = page.locator("#d-mode [data-energy]")
                assert math.isclose(float(reading.get_attribute("data-energy")), expected ** 2 / 2, rel_tol=1e-14)
                points = curve.get_attribute("points").split()
                assert points[0] == "48,125" and points[-1] == "382,125"
        time.press("Home")
        assert float(curve.get_attribute("data-amplitude")) == 1
        assert not errors, errors
        page.close()
    browser.close()

print("Appendix D heat decay, endpoints, squared norm and keyboard checks passed at four widths")
