"""Compare occupation moments to independent quadrature and counted path segments."""
import math
from pathlib import Path

from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]


def expected_by_quadrature(a, t):
    n = 4096
    dt = t / n
    values = [1.0] + [math.erf(a / math.sqrt(2 * dt * k)) for k in range(1, n + 1)]
    return dt / 3 * (values[0] + values[-1] + 4 * sum(values[1:-1:2]) + 2 * sum(values[2:-1:2]))


with serve(ROOT / "docs") as base, sync_playwright() as p:
    browser = launch(p)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(f"{base}/chapters/11-brownian-martingales/").ok
        horizon = page.locator("#ch11-horizon")
        band = page.locator("#ch11-band")
        figure = page.locator("#ch11-occupation")
        reading = figure.locator("[data-reading]")
        assert horizon.input_value() == "0"
        for a_quarters in (1, 2, 4):
            band.fill(str(a_quarters))
            for t_quarters in (1, 2, 4):
                horizon.fill(str(t_quarters))
                expected = float(reading.get_attribute("data-expected"))
                assert math.isclose(expected, expected_by_quadrature(a_quarters / 4, t_quarters / 4), abs_tol=1e-8)
                assert figure.locator("[data-counted]").count() == 64 * t_quarters
                count = figure.locator('[data-counted="true"]').count()
                assert float(reading.get_attribute("data-observed")) == count / 256
        before = reading.get_attribute("data-observed")
        horizon.press("Home")
        assert reading.get_attribute("data-expected") == reading.get_attribute("data-observed") == "0"
        horizon.press("End")
        assert reading.get_attribute("data-observed") == before
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 11 expected occupation quadrature, counted grid time and replay passed at four widths")
