"""Verify routed appendix rendering, references and the deterministic replay figure."""
import html
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

stage, out = (Path(arg).resolve() for arg in sys.argv[1:3])
letter = sys.argv[3]
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve

manifest = json.loads((stage / 'src/manifest.json').read_text())
entry = next(a for a in manifest['appendices'] if a['letter'] == letter)
source = (stage / 'src' / entry['source']).read_text()
target = stage / 'docs/appendices' / entry['slug'] / 'index.html'
built = BeautifulSoup(target.read_text(), 'html.parser')
main = built.main
delimiters = r'\\\(.*?\\\)|\\\[.*?\\\]'
source_math = [html.unescape(t) for t in re.findall(delimiters, source, re.S)]
assert re.findall(delimiters, main.get_text(), re.S) == source_math
ids = [node['id'] for node in built.select('[id]')]
assert len(ids) == len(set(ids))
assert manifest['author'] not in main.get_text() and manifest['author'] not in built.title.get_text()
titles = [node.get_text() for node in main.select('.definition h3,.theorem h3,.remark h3')]
tags = re.findall(r'\\tag\{([GH]\.\d+)\}', source)
assert tags == [f'{letter}.{i}' for i in range(1, len(tags) + 1)]
assert all(main.find(id='eq-' + tag.replace('.', '-')) for tag in tags)
if letter == 'H':
    assert [node['id'] for node in main.select('.definition h3,.theorem h3')] == [
        'definition-H-1', 'result-H-2', 'result-H-3']
    assert len(main.select('.theorem details')) == 2
else:
    assert not titles and not tags and not main.select('figure, details')
links = []
for a in main.select('a[href]'):
    url = urlsplit(a['href'])
    assert not url.scheme and not url.netloc
    path = (target.parent / unquote(url.path)).resolve() if url.path else target
    path = path / 'index.html' if path.is_dir() else path
    assert path.is_file(), a['href']
    page = built if path == target else BeautifulSoup(path.read_text(), 'html.parser')
    if url.fragment:
        assert page.find(id=unquote(url.fragment)), a['href']
    links.append(a['href'])
print(dict(appendix=letter, formulas=len(source_math), result_titles=titles, equation_tags=tags,
           checked_links=len(links)), flush=True)


def oracle(seed, count):
    values = []
    for _ in range(count):
        seed = (1664525 * seed + 1013904223) % 2**32
        values.append((seed + .5) / 2**32)
    return values


def check_figure(page):
    figure = page.locator('#apph-replay')
    seed = figure.get_by_role('slider', name='Seed', exact=True)
    count = figure.get_by_role('slider', name='Draw count', exact=True)
    reset = figure.get_by_role('button', name='Reset draw count', exact=True)
    img = figure.get_by_role('img')
    assert img.get_attribute('aria-label')
    reading = figure.locator('[data-reading]').and_(figure.get_by_role('status'))
    seed_output = figure.locator('output[for="apph-seed"]')
    count_output = figure.locator('output[for="apph-count"]')
    assert [seed.input_value(), count.input_value()] == ['1', '0']
    assert json.loads(reading.get_attribute('data-values')) == []
    seed.press('Home')
    # Read state, SVG and numeric outputs together after each keyboard event.
    inspect = """figure => ({
        draws: JSON.parse(figure.querySelector('[data-reading]').dataset.values),
        reading: figure.querySelector('[data-reading]').textContent,
        seed: Number(figure.querySelector('output[for=apph-seed]').value),
        count: Number(figure.querySelector('output[for=apph-count]').value),
        points: [...figure.querySelectorAll('svg circle')].map(p => [+p.getAttribute('cx'), +p.getAttribute('cy')]),
        reference: [...figure.querySelectorAll('svg [stroke-dasharray]')].map(p => +p.getAttribute('y1'))
    })"""
    for s in range(11):
        if s:
            seed.press('ArrowRight')
        count.press('Home')
        prefix = oracle(s, 32)
        for n in range(33):
            if n:
                count.press('ArrowRight')
            data = figure.evaluate(inspect)
            assert (data['seed'], data['count']) == (s, n)
            assert data['draws'] == prefix[:n]
            assert data['points'] == [[48 + 340*i/32, 205 - 160*u]
                                      for i, u in enumerate(prefix[:n], 1)]
            assert data['reference'] == [125]
            if n:
                mean = sum(prefix[:n]) / n
                assert f'Last output: {prefix[n-1]:.8f}' in data['reading']
                assert f'Mean: {mean:.6f}' in data['reading']
            else:
                assert data['reading'] == 'No draws yet; mean undefined.'
        reset.press('Space')
        assert count.input_value() == '0' and int(count_output.inner_text()) == 0
        assert seed.input_value() == str(s) and int(seed_output.inner_text()) == s
        assert json.loads(reading.get_attribute('data-values')) == []
        count.press('End')
        assert json.loads(reading.get_attribute('data-values')) == prefix
    # Exercise the library contract at uint32 extremes and at the preimages of its open endpoints.
    modulus = 2**32
    inverse = pow(1664525, -1, modulus)
    edge_seeds = [0, 2**31, modulus-1,
                  -1013904223 * inverse % modulus, (modulus-1-1013904223) * inverse % modulus]
    edge_values = page.evaluate("(seeds) => seeds.map(s => Array.from({length: 32}, rng(s)))", edge_seeds)
    assert edge_values == [oracle(s, 32) for s in edge_seeds]
    assert [edge_values[3][0], edge_values[4][0]] == [2**-33, 1 - 2**-33]
    return dict(figure_states=363, reset_replays=11, full_domain_edge_sequences=len(edge_seeds))


rows = []
with serve(stage / 'docs') as base, sync_playwright() as playwright:
    with launch(playwright) as browser:
        for width in (1280, 768, 390, 320):
            page = browser.new_page(viewport={'width': width, 'height': 950})
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error'
                    and not msg.location.get('url', '').endswith('/favicon.ico') else None)
            assert page.goto(base).ok
            page.get_by_role('link', name=f'Appendix {letter}:', exact=False).press('Enter')
            assert page.url == f"{base}/appendices/{entry['slug']}/index.html"
            page.wait_for_function("typeof window.renderExpandedMath === 'function'")
            details = page.locator('main details').all()
            for detail in details:
                body = detail.locator(':scope > :not(summary)').first
                assert detail.get_attribute('open') is None and not body.is_visible()
                detail.locator('summary').press('Enter')
                assert detail.get_attribute('open') is not None and body.is_visible()
            page.evaluate('window.renderExpandedMath()')
            assert not page.locator('main mjx-merror').count()
            assert page.locator('main mjx-container').count() == len(source_math)
            raw = page.locator('main').evaluate(r"""main => {
                const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
                const found = [];
                while (walker.nextNode()) {
                    const node = walker.currentNode;
                    if (!node.parentElement.closest('mjx-container, script, style')
                        && /\\[()[\]]/.test(node.data)) found.push(node.data.trim());
                }
                return found;
            }""")
            assert not raw and page.evaluate('document.documentElement.scrollWidth') <= width + 1
            if letter == 'G':
                page.locator('#registry-3').screenshot(path=out / f'appG-registry-{width}.png')
                link = page.get_by_role('link', name='8.2 A continuous version')
                link.press('Enter')
                assert page.url.endswith('/08-brownian-construction/index.html#continuous-version')
                figure_results = {}
            else:
                if width in (1280, 390):
                    details[0].screenshot(path=out / f'appH-proof-{width}.png')
                for detail in details:
                    detail.locator('summary').press('Enter')
                    assert detail.get_attribute('open') is None
                    assert not detail.locator(':scope > :not(summary)').first.is_visible()
                figure_results = check_figure(page)
                page.locator('#apph-replay').screenshot(path=out / f'appH-replay-{width}.png')
                page.reload()
                assert [
                    page.locator('#apph-seed').input_value(),
                    page.locator('#apph-count').input_value(),
                ] == ['1', '0']
                assert json.loads(page.locator('#apph-replay [data-reading]').get_attribute('data-values')) == []
            assert not errors and page.evaluate('document.documentElement.scrollWidth') <= width + 1
            row = dict(width=width, chromium=browser.version, expanded_and_recollapsed=len(details),
                       formulas=len(source_math), raw_tex=raw, browser_errors=errors, **figure_results)
            rows.append(row)
            print(row, flush=True)
            page.close()
(out / f'app{letter}-reader.json').write_text(json.dumps(rows, indent=2) + '\n')
