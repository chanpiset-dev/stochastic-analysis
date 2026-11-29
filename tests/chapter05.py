"""Exercise nested partition weights and verify the tower rule at four widths."""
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
        assert page.goto(f"{base}/chapters/05-conditional-expectation/").ok
        figure = page.locator("#ch05-partition")
        for label, expected in (
            ("Individual outcomes", [(0, 1), (2, 2), (4, 3), (8, 4)]),
            ("Consecutive pairs", [(Fraction(4, 3), 3), (Fraction(44, 7), 7)]),
            ("No distinction", [(Fraction(24, 5), 10)]),
        ):
            figure.get_by_role("radio", name=label).check()
            lines = figure.locator("[data-mean]").all()
            assert len(lines) == len(expected)
            for line, (mean, weight) in zip(lines, expected):
                assert float(line.get_attribute("data-mean")) == float(mean)
                assert int(line.get_attribute("data-weight")) == weight
            assert sum(Fraction(mean) * weight / 10 for mean, weight in expected) == Fraction(24, 5)
            assert figure.locator("[data-reading]").inner_text().endswith("Overall mean: 4.8")
        figure.get_by_role("radio", name="No distinction").press("ArrowLeft")
        assert figure.get_by_role("radio", name="Consecutive pairs").is_checked()
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 5 exact cell averages, weighted tower identity and keyboard checks passed at four widths")
