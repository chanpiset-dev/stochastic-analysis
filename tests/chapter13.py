"""Check the Brownian square telescoping identity and its time correction."""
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
        assert page.goto(f"{origin}/chapters/13-ito-formula/").ok
        time = page.locator("#ch13-time")
        mesh = page.locator("#ch13-refinement")
        reading = page.locator("#ch13-correction [data-reading]")
        assert time.input_value() == "0"
        for quarter in (1, 2, 4):
            time.fill(str(quarter))
            for level in (0, 1, 3, 6):
                mesh.fill(str(level))
                b, left, square, corrected = (
                    float(reading.get_attribute("data-" + key))
                    for key in ("brownian", "left", "squared", "corrected")
                )
                assert math.isclose(left + square, b * b, abs_tol=1e-13)
                assert math.isclose(corrected, b * b - quarter / 4, abs_tol=1e-13)
                assert math.isclose(corrected - left, square - quarter / 4, abs_tol=1e-13)
        time.press("Home")
        assert reading.get_attribute("data-corrected") == reading.get_attribute("data-left") == "0"
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 13 exact Brownian square correction and keyboard checks passed at four widths")
