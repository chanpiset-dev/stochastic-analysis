"""Compare the semigroup profile against independent Gaussian quadrature."""
import math
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]

def composition_at_one(s, t):
    variance = 0.25 + s
    if not t:
        return math.sqrt(0.25 / variance) * math.exp(-0.5 / variance)
    dz = 0.01
    profile = lambda z: math.sqrt(0.25 / variance) * math.exp(-z*z/(2*variance))
    density = lambda z: math.exp(-z*z/(2*t)) / math.sqrt(2*math.pi*t)
    return dz * sum(profile(1-z) * density(z)
                    for j in range(-1200,1200) for z in [(j+0.5)*dz])

with serve(ROOT / "docs") as origin, sync_playwright() as playwright:
    browser = launch(playwright)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(f"{origin}/chapters/18-markov-semigroups/").ok
        first = page.locator("#ch18-first")
        second = page.locator("#ch18-second")
        reading = page.locator("#ch18-semigroup [data-reading]")
        paths = page.locator("#ch18-semigroup svg polyline")
        assert first.input_value() == second.input_value() == "0"
        for i, j in ((0, 0), (0, 4), (2, 1), (4, 0), (4, 4)):
            first.fill(str(i))
            second.fill(str(j))
            variance = 0.25 + (i+j)/4
            assert float(reading.get_attribute("data-variance")) == variance
            assert math.isclose(float(reading.get_attribute("data-peak")), 0.5/math.sqrt(variance))
            assert math.isclose(float(reading.get_attribute("data-at-one")),
                                composition_at_one(i/4, j/4), abs_tol=1e-12)
            assert paths.nth(2).get_attribute("points") == paths.nth(3).get_attribute("points")
        for control in (first, second):
            control.focus()
            control.press("Home")
        assert reading.get_attribute("data-variance") == "0.25"
        assert not errors, errors
        page.close()
    browser.close()
print("Chapter 18 Gaussian convolution, composition and keyboard checks passed at four widths")
