"""Check the generated reader and every figure setting for one Batch 4 chapter."""
import html
import json
import math
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

stage = Path(sys.argv[1]).resolve()
evidence = Path(sys.argv[2]).resolve()
chapter = int(sys.argv[3])
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve

manifest = json.loads((stage / 'src/manifest.json').read_text())
entry = next(entry for entry in manifest['chapters'] if entry['number'] == chapter)
source = (stage / 'src' / entry['source']).read_text()
file = stage / 'docs/chapters' / entry['slug'] / 'index.html'
generated = BeautifulSoup(file.read_text(), 'html.parser')
assert manifest['author'] not in generated.main.get_text()
assert manifest['author'] not in generated.title.get_text()

# Compare against the literal manuscript so HTML parsing cannot silently drop a formula.
delimiters = r'\\\(.*?\\\)|\\\[.*?\\\]'
source_math = [html.unescape(tex) for tex in re.findall(delimiters, source, re.S)]
page_math = re.findall(delimiters, generated.main.get_text(), re.S)
assert page_math == source_math, (chapter, page_math, source_math)
ids = [node['id'] for node in generated.select('[id]')]
assert len(ids) == len(set(ids))
titles = generated.select('main :is(.definition,.theorem,.example) > h3')
result_ids = [int(re.match(rf'\w+ {chapter}\.(\d+)\b', node.get_text()).group(1)) for node in titles]
assert result_ids == list(range(1, len(titles) + 1))
tags = re.findall(r'\\tag\{(\d+\.\d+)\}', source)
assert tags == [f'{chapter}.{i}' for i in range(1, len(tags) + 1)]
assert all(generated.find(id='eq-' + tag.replace('.', '-')) for tag in tags)
links = []
for a in generated.select('main a[href]'):
    href = urlsplit(a['href'])
    if href.scheme or href.netloc:
        continue
    target = (file.parent / unquote(href.path)).resolve() if href.path else file
    target = target / 'index.html' if target.is_dir() else target
    assert target.is_file(), a['href']
    if href.fragment:
        page = generated if target == file else BeautifulSoup(target.read_text(), 'html.parser')
        assert page.find(id=unquote(href.fragment)), a['href']
    links.append(a['href'])
print(dict(chapter=chapter, linked_references=links, equations=tags, statements=result_ids,
           preserved_math_tokens=len(source_math)), flush=True)


def close(actual, expected, tolerance=1e-10):
    assert math.isclose(float(actual), expected, rel_tol=0, abs_tol=tolerance), (actual, expected)


def polyline(figure, index):
    return [tuple(map(float, xy.split(','))) for xy in
            figure.locator('svg polyline').nth(index).get_attribute('points').split()]


def check_figure(figure, value, benchmark):
    if chapter == 28:
        close(benchmark.get_attribute('data-benchmark'), 0)
        close(benchmark.get_attribute('data-cost'), value / 2)
        for color in ('#236b9b', '#a7482a'):
            bars = figure.locator(f'svg line[stroke="{color}"]').all()
            assert len(bars) == 2
            for bar, payoff in zip(bars, (0, value)):
                close(bar.get_attribute('y1'), 220)
                close(bar.get_attribute('y2'), 220 - 45 * payoff)
    elif chapter == 29:
        at_one = math.exp(.26 * value)
        close(benchmark.get_attribute('data-value'), at_one)
        # In exact arithmetic the spatial differences of s² are exact.
        expected = at_one * (.26 - math.sinh(.26 * .001) / .001)
        residual = float(benchmark.get_attribute('data-benchmark'))
        close(residual, expected, 2e-10)
        curves = [polyline(figure, i) for i in range(2)]
        for curve, factor in zip(curves, (at_one, 1)):
            assert len(curve) == 101
            for index, (x, y) in enumerate(curve):
                close(x, 52 + 3.4 * index)
                close(y, 220 - 30 * factor * (index / 50)**2)
        return abs(residual)
    else:
        expected = max(value, 1)
        close(benchmark.get_attribute('data-benchmark'), expected)
        marker = figure.locator('svg circle')
        close(marker.get_attribute('cx'), 52 + 170 * value)
        close(marker.get_attribute('cy'), 220 - 90 * expected)
        action = 'Tie: either action' if value == 1 else 'Contact: stop' if value > 1 else 'Continue'
        assert benchmark.inner_text().endswith(action)
        for i, expected_curve in enumerate((lambda a: a, lambda a: 1, lambda a: max(a, 1))):
            curve = polyline(figure, i)
            assert len(curve) == 101
            for index, (x, y) in enumerate(curve):
                close(x, 52 + 3.4 * index)
                close(y, 220 - 90 * expected_curve(index / 50))
    return 0


rows = []
with serve(stage / 'docs') as base, sync_playwright() as pw:
    with launch(pw) as browser:
        for width in (1280, 768, 390, 320):
            page = browser.new_page(viewport={'width': width, 'height': 950})
            errors = []
            page.on('pageerror', lambda event: errors.append(str(event)))
            page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error'
                    and not msg.location.get('url', '').endswith('/favicon.ico') else None)
            page.goto(base)
            page.get_by_role('link', name=f'Chapter {chapter}:', exact=False).click()
            assert page.url == f"{base}/chapters/{entry['slug']}/index.html"
            page.wait_for_function("typeof window.renderExpandedMath === 'function'")
            details = page.locator('main details').all()
            for detail in details:
                assert detail.get_attribute('open') is None
                detail.locator('summary').press('Enter')
                assert detail.get_attribute('open') is not None
            page.evaluate('window.renderExpandedMath()')
            assert not page.locator('main :is(.inline-math,.display-math,.math-block):not(:has(mjx-container))').count()
            assert not page.locator('mjx-merror').count()
            assert page.locator('main mjx-container').count() == len(source_math)
            raw_tex = page.locator('main').evaluate(r'''main => {
                const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
                const raw = [];
                while (walker.nextNode()) {
                    const node = walker.currentNode;
                    if (!node.parentElement.closest('mjx-container, script, style')
                        && /\\[()[\]]/.test(node.data)) raw.push(node.data.trim());
                }
                return raw;
            }''')
            assert not raw_tex, raw_tex
            assert page.evaluate('document.documentElement.scrollWidth') <= width + 1
            figure = page.locator(f'#ch{chapter}-fig')
            slider = figure.get_by_role('slider')
            numeric = figure.locator(f'output[for="ch{chapter}-parameter"]')
            benchmark = figure.locator('[data-reading]').and_(figure.get_by_role('status'))
            assert figure.get_by_role('img').get_attribute('aria-label')
            assert slider.input_value() == '0'
            slider.press('End')
            assert slider.input_value() == slider.get_attribute('max')
            slider.press('Home')
            assert slider.input_value() == '0'
            states = {28: (17, .25), 29: (21, .05), 30: (41, .05)}
            count, interval = states[chapter]
            peak = 0
            for index in range(count):
                value = index * interval
                if index:
                    slider.press('ArrowRight')
                close(slider.input_value(), value)
                close(numeric.inner_text(), value)
                assert benchmark.inner_text().strip()
                peak = max(peak, check_figure(figure, value, benchmark))
            figure.screenshot(path=evidence / f'ch{chapter}-figure-{width}.png', animations='disabled')
            slider.press('Home')
            close(numeric.inner_text(), 0)
            check_figure(figure, 0, benchmark)
            page.reload()
            assert slider.input_value() == '0'
            close(numeric.inner_text(), 0)
            check_figure(figure, 0, benchmark)
            assert not errors, errors
            rows.append(dict(width=width, states=count, chromium=browser.version,
                             expanded_details=len(details), math=len(source_math),
                             raw_tex=raw_tex, browser_errors=errors, peak_residual=peak))
            print(rows[-1], flush=True)
            page.close()
(evidence / f'ch{chapter}-browser.json').write_text(json.dumps(rows, indent=2) + '\n')
