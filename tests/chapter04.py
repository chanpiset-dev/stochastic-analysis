"""Four-width convergence figure checks with independent probability benchmarks."""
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
        assert page.goto(f"{base}/chapters/04-modes-of-convergence/").ok

        sequence = page.locator("#ch04-typewriter-input")
        reading = page.locator("#ch04-typewriter [data-reading]")
        for level in range(1, 7):
            bins = 2 ** level
            cell = int(3 / 8 * bins)
            sequence.fill(str(bins - 1 + cell))
            assert reading.get_attribute("data-included") == "1"
            assert f"1/{bins} ·" in reading.inner_text()
            sequence.fill(str(bins - 1 + (cell + 1) % bins))
            assert reading.get_attribute("data-included") == "0"

        size = page.locator("#ch04-mean-input")
        average = page.locator("#ch04-mean [data-reading]")
        size.press("End")
        before = average.get_attribute("data-mean")
        assert average.inner_text().endswith("Exact variance: 1/512")
        size.press("Home")
        assert average.inner_text().endswith("Exact variance: 1/4")
        size.press("End")
        assert average.get_attribute("data-mean") == before

        normal = page.locator("#ch04-normal-input")
        for n in (4, 17, 64):
            normal.fill(str(n))
            bars = page.locator("#ch04-normal [data-mass]").all()
            assert len(bars) == n + 1
            masses = [float(bar.get_attribute("data-mass")) for bar in bars]
            locations = [float(bar.get_attribute("data-location")) for bar in bars]
            for k, mass in enumerate(masses):
                assert math.isclose(mass, math.comb(n, k) / 2 ** n, rel_tol=1e-14)
            assert math.isclose(sum(masses), 1)
            assert abs(sum(z * p for z, p in zip(locations, masses))) < 1e-14
            assert math.isclose(sum(z * z * p for z, p in zip(locations, masses)), 1)
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 4 dyadic, seeded mean and exact binomial benchmarks passed at four widths")
