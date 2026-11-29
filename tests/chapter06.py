"""Check the stopped walk, exact enumeration, and Doob's bound."""
from itertools import accumulate, product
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
        assert page.goto(f"{base}/chapters/06-processes-and-martingales/").ok
        horizon = page.locator("#ch06-horizon")
        barrier = page.locator("#ch06-barrier")
        reading = page.locator("#ch06-walk [data-reading]")
        assert horizon.input_value() == "0"
        for n, a in ((0, 1), (2, 2), (6, 3), (12, 2), (12, 5)):
            horizon.fill(str(n))
            barrier.fill(str(a))
            hits = stopped = terminal_abs = 0
            for increments in product((-1, 1), repeat=n):
                values = [0, *accumulate(increments)]
                first = next((value for value in values if abs(value) >= a), None)
                hits += first is not None
                stopped += values[-1] if first is None else first
                terminal_abs += abs(values[-1])
            assert int(reading.get_attribute("data-hits")) == hits
            assert int(reading.get_attribute("data-total")) == 2 ** n
            assert int(reading.get_attribute("data-terminal-abs")) == terminal_abs
            assert int(reading.get_attribute("data-stopped-sum")) == stopped == 0
            assert a * hits <= terminal_abs
        horizon.press("Home")
        assert page.locator("#ch06-walk [data-stop]").get_attribute("data-stop") == "0"
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 6 stopping, path enumeration, maximal bound and keyboard checks passed at four widths")
