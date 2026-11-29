"""Check the exact displayed error against quadrature of the coupled kernel."""
import math
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]

def independent_rms(a, count):
    h = 1 / count
    total = ((1 - a * h) ** count - math.exp(-a)) ** 2
    slices = 32
    for j in range(count):
        weight = (1 - a * h) ** (count - 1 - j)
        integrand = [
            (weight - math.exp(-a * (1 - (j + k / slices) * h))) ** 2
            for k in range(slices + 1)
        ]
        total += h / (3 * slices) * (
            integrand[0] + integrand[-1]
            + 4 * sum(integrand[1:-1:2]) + 2 * sum(integrand[2:-1:2])
        )
    return math.sqrt(total)

with serve(ROOT / "docs") as origin, sync_playwright() as playwright:
    browser = launch(playwright)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(f"{origin}/chapters/16-numerical-sdes/").ok
        rate = page.locator("#ch16-rate")
        level = page.locator("#ch16-refinement")
        reading = page.locator("#ch16-convergence [data-reading]")
        for a in (0.5, 1, 2):
            rate.fill(str(a))
            for index in (2, 4, 6, 8):
                level.fill(str(index))
                count = 2 ** index
                assert int(reading.get_attribute("data-steps")) == count
                assert math.isclose(float(reading.get_attribute("data-error")),
                                    independent_rms(a, count), rel_tol=2e-7)
        level.focus()
        level.press("Home")
        assert reading.get_attribute("data-steps") == "4"
        assert not errors, errors
        page.close()
    browser.close()
print("Chapter 16 exact OU kernel quadrature and keyboard checks passed at four widths")
