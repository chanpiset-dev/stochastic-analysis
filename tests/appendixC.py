"""Check exact Picard polynomial coefficients through browser controls."""
import math
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]

with serve(ROOT / "docs") as base, sync_playwright() as playwright:
    browser = launch(playwright)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        response = page.goto(f"{base}/appendices/c-ordinary-differential-equations/")
        assert response.ok
        slider = page.get_by_role("slider", name="Iteration index")
        approx = page.locator('[data-curve="Selected Picard iterate"]')
        exact = page.locator('[data-curve="Exact exponential"]')
        assert math.isclose(float(exact.get_attribute("data-end-value")), math.e, rel_tol=1e-15)
        assert float(approx.get_attribute("data-end-value")) == 1
        slider.press("ArrowRight")
        assert float(approx.get_attribute("data-end-value")) == 2
        slider.press("ArrowRight")
        assert float(approx.get_attribute("data-end-value")) == 2.5
        slider.press("End")
        endpoint = float(approx.get_attribute("data-end-value"))
        assert math.isclose(endpoint, sum(1 / math.factorial(k) for k in range(11)), rel_tol=1e-15)
        assert 0 < math.e - endpoint <= math.e / math.factorial(11)
        assert page.locator("#c-picard-index-value").inner_text() == "10"
        slider.press("Home")
        assert float(approx.get_attribute("data-end-value")) == 1
        assert not errors, errors
        page.close()
    browser.close()

print("Appendix C Picard curve benchmarks and keyboard controls passed at four widths")
