"""Verify exact interpolated variance, path coordinates and seeded replay."""
from fractions import Fraction
import math
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]
state = 701
walk = [0]
for _ in range(64):
    state = (1664525 * state + 1013904223) % 2 ** 32
    walk.append(walk[-1] + (1 if state >= 2 ** 31 else -1))

with serve(ROOT / "docs") as base, sync_playwright() as p:
    browser = launch(p)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(f"{base}/chapters/07-random-walks/").ok
        horizon = page.locator("#ch07-time")
        steps = page.locator("#ch07-steps")
        reading = page.locator("#ch07-scaling [data-reading]")
        assert horizon.input_value() == "0"
        for n, percent in ((7, 0), (7, 33), (16, 50), (64, 99), (64, 100)):
            steps.fill(str(n))
            horizon.fill(str(percent))
            k, remainder = divmod(n * percent, 100)
            r = Fraction(remainder, 100)
            variance = (k + r ** 2) / n
            position = walk[k] + (r * (walk[k + 1] - walk[k]) if k < n else 0)
            assert math.isclose(float(reading.get_attribute("data-variance")), float(variance), abs_tol=1e-14)
            assert math.isclose(float(reading.get_attribute("data-position")), float(position) / math.sqrt(n), abs_tol=1e-14)
            assert page.locator("#ch07-scaling [data-visible-points]").get_attribute("data-visible-points") == str(k + 1 + bool(r))
        horizon.press("Home")
        assert reading.get_attribute("data-position") == reading.get_attribute("data-variance") == "0"
        horizon.press("End")
        assert reading.get_attribute("data-variance") == "1"
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 7 variance, interpolation, seeded path and keyboard checks passed at four widths")
