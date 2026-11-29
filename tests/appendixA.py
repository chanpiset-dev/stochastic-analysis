"""Check exact Appendix A figure values and keyboard interaction."""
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
        response = page.goto(f"{base}/appendices/a-real-analysis/")
        assert response.ok

        tail = page.get_by_role("slider", name="Final partial-sum index")
        points = page.locator("#a-tail-plot [data-sum]")
        assert tail.input_value() == "3"
        assert points.count() == 4
        assert page.locator("#a-tail-error").inner_text() == "Exact tail error: 1/8"
        tail.press("Home")
        assert points.count() == 1
        assert float(points.first.get_attribute("data-sum")) == 0
        assert page.locator("#a-tail-error").inner_text() == "Exact tail error: 1"
        tail.fill("7")
        assert points.count() == 8
        assert float(points.last.get_attribute("data-sum")) == 127 / 128
        assert page.locator("#a-tail-index-value").inner_text() == "7"
        assert page.locator("#a-tail-error").inner_text() == "Exact tail error: 1/128"
        tail.press("End")
        assert points.count() == 13
        assert float(points.last.get_attribute("data-sum")) == 4095 / 4096

        power = page.get_by_role("slider", name="Power")
        curves = page.locator("#a-power-plot polyline")
        assert power.input_value() == "2"
        assert [float(curve.get_attribute("data-end-value")) for curve in curves.all()] == [1, 1 / 4]
        power.press("Home")
        assert [float(curve.get_attribute("data-end-value")) for curve in curves.all()] == [1, 1 / 2]
        power.press("ArrowRight")
        assert page.locator("#a-power-value").inner_text() == "2"
        power.press("End")
        assert [float(curve.get_attribute("data-end-value")) for curve in curves.all()] == [1, 1 / 4096]
        assert page.locator("#a-power-error").inner_text().endswith("1/4096")
        assert page.locator("#a-power-plot").evaluate("(plot) => plot.getBoundingClientRect().width") <= width
        assert not errors, errors
        page.close()
    browser.close()

print("Appendix A exact figure benchmarks and keyboard controls passed at four widths")
