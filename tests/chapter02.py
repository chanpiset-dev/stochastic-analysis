"""Exact area and section benchmarks with keyboard checks for Chapter 2."""
from fractions import Fraction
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
        assert page.goto(f"{base}/chapters/02-lebesgue-integration/").ok
        assert page.locator("figure[data-integral-figure]").count() == 7
        assert page.locator("#ch02-simple [data-reading]").inner_text() == "Integral: 5/4"
        assert page.locator("#ch02-simple svg rect").count() == 2
        assert page.locator("#ch02-partitions svg polyline").count() == 2
        assert page.locator("#ch02-signed svg polygon").count() == 2
        assert page.locator("#ch02-signed [data-reading]").inner_text().endswith("Integral: 0")

        monotone = page.locator("#ch02-monotone-input")
        for level, key in ((1, "Home"), (2, "ArrowRight"), (6, "End")):
            monotone.press(key)
            bins = 2 ** level
            area = sum(Fraction(i * i, bins ** 3) for i in range(bins))
            assert area < Fraction(1, 3)
            assert page.locator("#ch02-monotone [data-reading]").inner_text() == f"Step integral: {float(area):.6f} · Target: 1/3"
            assert page.locator("#ch02-monotone svg rect").count() == bins
            assert page.locator("#ch02-monotone svg circle").count() == 2 * bins + 1

        spike = page.locator("#ch02-spike-input")
        spike.press("End")
        assert page.locator("#ch02-spike [data-reading]").inner_text() == "Width: 1/8 · Height: 8 · Integral: 1"
        spike_rect = page.locator("#ch02-spike svg rect")
        assert float(spike_rect.get_attribute("width")) == 348 / 8
        assert float(spike_rect.get_attribute("height")) == 145

        powers = page.locator("#ch02-dominated-input")
        powers.press("Home")
        assert page.locator("#ch02-dominated [data-reading]").inner_text() == "Integral: 1/2"
        powers.press("End")
        assert page.locator("#ch02-dominated [data-reading]").inner_text() == "Integral: 1/13"

        section = page.locator("#ch02-triangle-input")
        for percent in (0, 25, 100):
            section.fill(str(percent))
            assert page.locator("#ch02-triangle [data-reading]").inner_text() == f"Section length: {percent/100:.2f} · Triangle area: 1/2"
            segment = page.locator("#ch02-triangle svg line").last
            assert abs(float(segment.get_attribute("y1")) - float(segment.get_attribute("y2"))) == 145 * percent / 100
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 2 figures and four-width numerical and keyboard benchmarks passed")
