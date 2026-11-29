"""Check adapted step weights, the isometry benchmark and keyboard replay."""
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
        assert page.goto(f"{origin}/chapters/12-stochastic-integration/").ok
        time = page.locator("#ch12-time")
        weight = page.locator("#ch12-weight")
        reading = page.locator("#ch12-integral [data-reading]")
        assert time.input_value() == "0"
        time.fill("32")
        halfway = float(reading.get_attribute("data-brownian"))
        late_weight = 2 if halfway >= 0 else 1
        for a in (-2, 0, 1, 2):
            weight.fill(str(a))
            for step in (0, 17, 32, 47, 64):
                time.fill(str(step))
                brownian = float(reading.get_attribute("data-brownian"))
                expected_sum = a * brownian if step <= 32 else a * halfway + late_weight * (brownian - halfway)
                assert math.isclose(float(reading.get_attribute("data-integral")), expected_sum, abs_tol=1e-14)
                variance = a*a*min(step, 32)/64 + 2.5*max(step-32, 0)/64
                assert float(reading.get_attribute("data-variance")) == variance
        time.press("Home")
        assert reading.get_attribute("data-integral") == reading.get_attribute("data-variance") == "0"
        time.press("End")
        assert reading.get_attribute("data-variance") == "3.25"
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 12 predictable step weights and isometry passed at four widths")
