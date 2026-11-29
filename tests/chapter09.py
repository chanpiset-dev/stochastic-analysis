"""Verify nested sampled partitions, observed variation and exact moments."""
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
        assert page.goto(f"{base}/chapters/09-path-regularity/").ok
        horizon = page.locator("#ch09-horizon")
        mesh = page.locator("#ch09-mesh")
        reading = page.locator("#ch09-variation [data-reading]")
        nodes = page.locator("#ch09-variation [data-node-value]")
        assert horizon.input_value() == "0"
        assert nodes.count() == 1
        for quarter in (1, 2, 4):
            horizon.fill(str(quarter))
            previous = []
            for level in (0, 1, 4, 8):
                mesh.fill(str(level))
                n = 2 ** level
                values = nodes.evaluate_all("(points) => points.map(point => Number(point.dataset.nodeValue))")
                assert len(values) == n + 1
                if previous:
                    assert values[::n // (len(previous) - 1)] == previous
                previous = values
                increments = [b - a for a, b in zip(values, values[1:])]
                assert math.isclose(float(reading.get_attribute("data-squared")), sum(x*x for x in increments), abs_tol=1e-13)
                assert math.isclose(float(reading.get_attribute("data-absolute")), sum(abs(x) for x in increments), abs_tol=1e-13)
                assert float(reading.get_attribute("data-expected")) == quarter / 4
                assert float(reading.get_attribute("data-variance")) == 2 * (quarter / 4) ** 2 / n
        horizon.press("Home")
        assert nodes.count() == 1 and reading.get_attribute("data-squared") == "0"
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 9 seeded partitions, variation sums, exact moments and keyboard checks passed at four widths")
