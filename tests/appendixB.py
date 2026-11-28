"""Validate the norm and orthogonal projection benchmarks at four widths."""
from pathlib import Path
import math

from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]

with serve(ROOT / "docs") as base, sync_playwright() as p:
    browser = launch(p)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(f"{base}/appendices/b-functional-analysis/").ok
        norms = page.locator("#b-norm-input")
        reading = page.locator("#b-norm [data-reading]")
        assert math.isclose(float(reading.inner_text().split()[-1]), math.sqrt(1 / 3))
        norms.press("Home")
        assert reading.inner_text() == "Integral: 1/2 · Norm: 0.5"
        norms.press("End")
        assert math.isclose(float(reading.inner_text().split()[-1]), (1 / 9) ** (1 / 8))

        slider = page.locator("#b-projection-input")
        readout = page.locator("#b-projection [data-reading]")
        assert readout.inner_text() == "Projection: (2, 2) · Squared lengths: 10 = 8 + 2"
        for height in range(5):
            slider.fill(str(height))
            coordinate = float(page.locator("#b-projection [data-coordinate]").get_attribute("data-coordinate"))
            residual = float(page.locator("#b-projection [data-residual-square]").get_attribute("data-residual-square"))
            assert (3 - coordinate) + (height - coordinate) == 0
            assert 9 + height ** 2 == 2 * coordinate ** 2 + residual
        slider.press("Home")
        assert slider.input_value() == "0"
        assert not errors, errors
        page.close()
    browser.close()

print("Appendix B norm and orthogonality benchmarks passed at four widths")
