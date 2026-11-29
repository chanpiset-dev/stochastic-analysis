"""Supplement unchanged repository gates with exact tests for revised figures."""
import math
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "tests"))
from browser import launch, serve

unit = sys.argv[1]
import json
manifest = json.loads((root / "src/manifest.json").read_text())
slugs = {f"ch{entry['number']:02}": f"chapters/{entry['slug']}" for entry in manifest["chapters"]}
slugs.update({f"app{entry['letter']}": f"appendices/{entry['slug']}" for entry in manifest["appendices"]})


def appendix_a(page):
    slider = page.locator("#a-tail-index")
    guide = page.locator("[data-tail-gap]")
    for n in range(13):
        slider.fill(str(n))
        assert float(guide.get_attribute("data-tail-gap")) == 2 ** -n
        y1, y2 = (float(guide.get_attribute(key)) for key in ("y1", "y2"))
        assert y1 - y2 == 132 * 2 ** -n
    slider.press("Home")
    assert float(guide.get_attribute("data-tail-gap")) == 1
    slider.fill("3")


def chapter_3(page):
    first = page.locator("#ch03-dice-cutoff")
    second = page.locator("#ch03-dice-second")
    separate = page.locator("#ch03-dice-separate")
    copy = page.locator("#ch03-dice-copy")
    separate.press("Space")
    assert second.is_enabled()
    for copied in (False, True):
        copy.set_checked(copied)
        for a in range(1, 7):
            first.fill(str(a))
            for b in range(1, 7):
                second.fill(str(b))
                possible, selected = page.locator("#ch03-dice > svg").evaluate(
                    """svg => [
                        svg.querySelectorAll('[data-possible="true"]').length,
                        svg.querySelectorAll('[data-selected="true"]').length
                    ]"""
                )
                exact_count = min(a, b) if copied else a * b
                assert (possible, selected) == (6 if copied else 36, exact_count)
                assert page.locator("#ch03-dice [data-reading]").inner_text().startswith(
                    f"Joint probability: {exact_count}/{possible} ·"
                )
    second.press("Home")
    assert second.input_value() == "1"
    separate.press("Space")
    assert second.is_disabled() and second.input_value() == first.input_value()

    b_slider = page.locator("#ch03-cov-weight")
    scale = page.locator("#ch03-cov-scale")
    readings = page.locator("#ch03-cov [data-reading]")
    summary = page.locator("[data-covariance-summary]")
    for b in (-2, -0.7, 0, 0.3, 2):
        b_slider.fill(str(b))
        for sigma in (0, 0.1, 0.6, 1):
            scale.fill(str(sigma))
            values = tuple(map(float, readings.get_attribute("data-covariance").split(",")))
            assert all(math.isclose(actual, expected, abs_tol=1e-12)
                       for actual, expected in zip(values, (1, b, b, b*b + sigma*sigma), strict=True))
            determinant = float(readings.inner_text().split("Determinant: ")[1])
            assert math.isclose(determinant, sigma*sigma, abs_tol=1e-12)
            rank, correlation = summary.inner_text().split(" · ")
            assert rank == f"Rank: {1 if sigma == 0 else 2}"
            if b == sigma == 0:
                assert correlation == "Correlation: undefined"
            else:
                assert math.isclose(float(correlation.split(": ")[1]),
                                    b / math.hypot(b, sigma), abs_tol=0.0005)
            points = page.locator("#ch03-cov > svg > polyline").get_attribute("points").split()
            for index, point in enumerate(points):
                x, y = map(float, point.split(","))
                angle = 2 * math.pi * index / 128
                assert math.isclose(x, 208 + 42 * math.cos(angle), abs_tol=1e-10)
                assert math.isclose(y, 143 - 42 * (b * math.cos(angle) + sigma * math.sin(angle)),
                                    abs_tol=1e-10)
                assert 0 < x < 420 and 0 < y < 280
    scale.press("Home")
    assert scale.input_value() == "0"
    scale.press("ArrowRight")
    assert scale.input_value() == "0.1"
    omitted = page.get_by_role("radio", name="Omitted")
    omitted.press("Space")
    assert scale.is_disabled() and "Rank: 1" in summary.inner_text()
    omitted.press("ArrowLeft")
    assert scale.is_enabled() and scale.input_value() == "0.1"
    assert "Rank: 2" in summary.inner_text()
    copy.set_checked(True)
    separate.set_checked(True)
    first.fill("5")
    second.fill("3")
    b_slider.fill("1.4")
    scale.fill("0.5")


with serve(root / "docs") as base, sync_playwright() as playwright:
    browser = launch(playwright)
    for width in (1280, 768, 390, 320):
        page = browser.new_page(viewport={"width": width, "height": 950})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        assert page.goto(f"{base}/{slugs[unit]}/").ok
        start = page.locator("main input").evaluate_all("inputs => inputs.map(i => [i.value, i.checked])")
        exercises = {"appA": appendix_a, "ch03": chapter_3}
        if unit in exercises:
            exercises[unit](page)
        page.evaluate("MathJax.startup.promise")
        page.locator("main details").evaluate_all("details => details.forEach(d => d.open = true)")
        page.evaluate("window.renderExpandedMath()")
        page.wait_for_function("""
            [...document.querySelectorAll('main .inline-math, main .display-math')]
            .every(e => e.querySelector('mjx-container'))
        """, timeout=30000)
        assert page.locator("mjx-merror").count() == 0
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
        assert not errors, errors
        for index, figure in enumerate(page.locator("main figure, main [data-lab]").all(), 1):
            name = figure.get_attribute("id") or f"figure-{index}"
            figure.screenshot(path=root / f"audits/academic-autonomous/{unit}/{name}-{width}.png")
        assert page.reload().ok
        assert page.locator("main input").evaluate_all("inputs => inputs.map(i => [i.value, i.checked])") == start
        print(unit, width, "expanded math, overflow, reload defaults and figure capture passed"
              + (" including exact benchmarks and keyboard checks" if unit in exercises else ""), flush=True)
        page.close()
    browser.close()
