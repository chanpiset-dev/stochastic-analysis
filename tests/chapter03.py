"""Four-width benchmarks for joint dice probabilities and Gaussian covariance."""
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
        assert page.goto(f"{base}/chapters/03-probability-spaces/").ok
        grid = page.locator("#ch03-dice")
        faces = grid.locator("#ch03-dice-cutoff")
        assert grid.locator("[data-outcome]").count() == 36
        assert grid.locator("[data-marginal]").count() == 12
        for value in (1, 2, 5, 6):
            faces.fill(str(value))
            assert grid.locator('[data-selected="true"]').count() == value ** 2
            assert grid.locator("[data-reading]").inner_text() == f"Joint probability: {value ** 2}/36 · Each marginal: {value}/6"
        faces.press("Home")
        assert grid.locator('[data-selected="true"]').count() == 1

        gaussian = page.locator("#ch03-cov")
        coefficient = gaussian.locator("#ch03-cov-weight")
        reading = gaussian.locator("[data-covariance]")
        for b in (-2, 0, 2):
            coefficient.fill(str(b))
            for sigma, label in ((1, "Included"), (0, "Omitted")):
                gaussian.get_by_role("radio", name=label).check()
                assert reading.get_attribute("data-covariance") == f"1,{b},{b},{b*b+sigma*sigma}"
                assert reading.inner_text().endswith(f"Determinant: {sigma*sigma}")
                points = gaussian.locator(":scope > svg > polyline").get_attribute("points").split()
                if not sigma:
                    for point in points:
                        x, y = map(float, point.split(","))
                        assert abs((143 - y) - b * (x - 208)) < 1e-10
        coefficient.press("End")
        assert coefficient.input_value() == "2"
        assert not errors, errors
        page.close()
    browser.close()

print("Chapter 3 figures passed exact probability, covariance, singular geometry and keyboard checks at four widths")
