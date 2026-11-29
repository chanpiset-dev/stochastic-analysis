"""Validate dyadic refinement, replay, and variance min(t,t) with covariance min(s,t)."""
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
        assert page.goto(f"{base}/chapters/08-brownian-construction/").ok
        level = page.locator("#ch08-level")
        reading = page.locator("#ch08-dyadic [data-reading]")
        assert level.input_value() == "0"
        initial = []
        previous = []
        for n in range(7):
            level.fill(str(n))
            nodes = page.locator("#ch08-dyadic [data-node]").all()
            assert len(nodes) == 2 ** n + 1
            values = [point.get_attribute("data-value") for point in nodes]
            if n == 0:
                initial = values
                assert values[0] == "0"
            else:
                assert values[::2] == previous
            previous = values
            for i, point in enumerate(nodes):
                assert math.isclose(float(point.get_attribute("data-variance")), i / 2 ** n, abs_tol=1e-14)
            assert float(reading.get_attribute("data-covariance")) == (0.5 if n else 0)
        level.press("Home")
        assert [point.get_attribute("data-value") for point in page.locator("#ch08-dyadic [data-node]").all()] == initial
        level.press("End")
        assert page.locator("#ch08-dyadic [data-node]").count() == 65
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 8 covariance, dyadic node preservation, replay and keyboard checks passed at four widths")
