"""Verify seeded replay and the exact Monte Carlo variance benchmark."""
from pathlib import Path
import math

from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]


def exact_prefix(seed, n):
    state = seed
    numerator = 0
    for _ in range(n):
        state = (1664525 * state + 1013904223) % (2 ** 32)
        numerator += 2 * state + 1
    return numerator / (n * 2 ** 33)


with serve(ROOT / "docs") as base, sync_playwright() as p:
    browser = launch(p)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 900})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(f"{base}/appendices/e-numerical-analysis/").ok
        size = page.locator("#e-sample-size")
        output = page.locator("#e-monte-carlo [data-reading]")
        assert size.input_value() == "1"
        for seed in (11, 29, 11):
            page.get_by_role("radio", name=str(seed), exact=True).check()
            for n, key in ((1, "Home"), (2, "ArrowRight"), (128, "End")):
                size.press(key)
                assert math.isclose(float(output.get_attribute("data-estimate")), exact_prefix(seed, n), rel_tol=1e-14)
                assert float(output.get_attribute("data-variance")) == 1 / (12 * n)
                assert output.inner_text().endswith(f"Exact variance: 1/{12*n}")
        assert not errors, errors
        page.close()
    browser.close()

print("Appendix E exact seeded prefix and inverse-size variance passed at four widths")
