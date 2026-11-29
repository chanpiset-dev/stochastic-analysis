"""Compare the reflection CDF chart to the independent error function."""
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
        assert page.goto(f"{base}/chapters/10-markov-properties/").ok
        time = page.locator("#ch10-time")
        level = page.locator("#ch10-level")
        readout = page.locator("#ch10-first-passage [data-reading]")
        assert time.input_value() == "0"
        assert readout.get_attribute("data-probability") == "0"
        for a in (0.5, 1, 2, 3):
            level.fill(str(int(2 * a)))
            previous = 0.0
            for t in (0.05, 0.25, 1, 2, 4):
                time.fill(str(int(20 * t)))
                result = float(readout.get_attribute("data-probability"))
                assert math.isclose(result, math.erfc(a / math.sqrt(2 * t)), abs_tol=1e-8)
                assert result >= previous
                previous = result
        level.fill("2")
        time.fill("20")
        reference = float(readout.get_attribute("data-probability"))
        level.fill("4")
        time.fill("80")
        assert float(readout.get_attribute("data-probability")) == reference
        time.press("Home")
        assert readout.get_attribute("data-probability") == "0"
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 10 reflection CDF, scale law and keyboard checks passed at four widths")
