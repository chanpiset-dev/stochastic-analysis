"""Check tilt normalization, mean, variance and the time-zero point mass."""
import math
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]

def integrated_likelihood(a, t):
    dz = 0.01
    return sum(dz * math.exp(-z*z/(2*t)) / math.sqrt(2*math.pi*t)
               * math.exp(a*z-a*a*t/2)
               for k in range(-1400, 1400) for z in [(k+0.5)*dz])

with serve(ROOT / "docs") as origin, sync_playwright() as playwright:
    browser = launch(playwright)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(f"{origin}/chapters/17-measure-changes/").ok
        time = page.locator("#ch17-time")
        rate = page.locator("#ch17-rate")
        reading = page.locator("#ch17-drift [data-reading]")
        paths = page.locator("#ch17-drift svg polyline")
        assert paths.count() == 0
        for a in (-2, -0.5, 0, 1, 2):
            rate.fill(str(a))
            for quarter in (1, 2, 4):
                time.fill(str(quarter))
                t = quarter/4
                assert paths.count() == 2
                assert math.isclose(float(reading.get_attribute("data-mean")), a*t, abs_tol=1e-12)
                assert float(reading.get_attribute("data-variance")) == t
                assert math.isclose(float(reading.get_attribute("data-at-zero")), math.exp(-a*a*t/2))
                assert math.isclose(integrated_likelihood(a, t), 1, abs_tol=1e-12)
        time.focus()
        time.press("Home")
        assert paths.count() == 0
        assert reading.get_attribute("data-variance") == "0"
        assert not errors, errors
        page.close()
    browser.close()
print("Chapter 17 exact drift and likelihood quadrature passed at four widths")
