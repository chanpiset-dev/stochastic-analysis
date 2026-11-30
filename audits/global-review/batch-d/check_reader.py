"""Validate rendered Appendix A–H text, routes, figures and accessible controls."""
import ast
import html
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

stage, out = [Path(arg).resolve() for arg in sys.argv[1:3]]
sys.path.insert(0, str(stage / 'tests'))
from browser import launch, serve

docs = stage / 'docs'
manifest = json.loads((stage / 'src/manifest.json').read_text())
appendices = manifest['appendices']
cached = {}


def parse(path):
    if path not in cached:
        cached[path] = BeautifulSoup(path.read_text(), 'html.parser')
    return cached[path]


def structure(appendix):
    file = docs / 'appendices' / appendix['slug'] / 'index.html'
    raw = (stage / 'src' / appendix['source']).read_text()
    page = parse(file)
    expected = [html.unescape(m) for m in re.findall(r'\\\(.*?\\\)|\\\[.*?\\\]', raw, re.S)]
    actual = re.findall(r'\\\(.*?\\\)|\\\[.*?\\\]', page.main.get_text(), re.S)
    assert actual == expected, (appendix['letter'], len(actual), len(expected))
    assert manifest['author'] not in page.main.get_text() and manifest['author'] not in page.title.get_text()
    ids = [node['id'] for node in page.select('[id]')]
    assert len(ids) == len(set(ids)), appendix['letter']
    tags = re.findall(r'\\tag\{([A-H]\.\d+)\}', raw)
    assert len(tags) == len(set(tags))
    for tag in tags:
        assert page.main.find(id='eq-' + tag.replace('.', '-')), tag
    routes = []
    for node in page.select('main a[href],nav a[href]'):
        url = urlsplit(node['href'])
        if url.scheme or url.netloc:
            continue
        dest = (file.parent / unquote(url.path)).resolve() if url.path else file
        dest = dest / 'index.html' if dest.is_dir() else dest
        assert dest.is_file(), (file, node['href'])
        if url.fragment:
            assert parse(dest).find(id=unquote(url.fragment)), (file, node['href'])
        routes.append(node['href'])
    figures = page.select('main figure, main [data-lab]')
    assert all(f.get('data-lab') or (f.get('id') and f.h3) for f in figures)
    return dict(appendix=appendix['letter'], formulas=len(expected), equation_tags=tags,
                links=len(routes), figures=[f.get('id') or f['data-lab'] for f in figures])


def recover_raw(page):
    return page.locator('main').evaluate(r"""main => {
        const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
        const raw = [];
        while (walker.nextNode()) {
            const node = walker.currentNode;
            if (!node.parentElement.closest('mjx-container,script,style,pre,code')
                && /\\[()[\]]/.test(node.data)) raw.push(node.data.trim());
        }
        return raw;
    }""")


def controls(page):
    figures = page.locator('main figure').all()
    n = 0
    for figure in figures:
        for slider in figure.get_by_role('slider').all():
            control = slider.get_attribute('id')
            assert figure.locator(f'label[for="{control}"]').inner_text().strip(), control
            output = figure.locator(f'output.parameter-value[for="{control}"]')
            assert output.is_visible(), control
            original = slider.input_value()
            for key, bound in [('Home','min'), ('End','max')]:
                slider.press(key)
                assert float(slider.input_value()) == float(slider.get_attribute(bound)), control
                assert re.search(r'\d', output.inner_text()), control
            slider.fill(original)
            n += 1
        assert figure.get_by_role('img').count(), figure.get_attribute('id')
        radios = figure.get_by_role('radio').all()
        if radios:
            radios[0].press('ArrowRight')
            assert radios[1].is_checked()
            radios[1].press('ArrowLeft')
            assert radios[0].is_checked()
        reset = figure.get_by_role('button', name='Reset draw count')
        if reset.count():
            slider = figure.get_by_role('slider', name='Draw count')
            slider.press('End')
            reset.press('Enter')
            assert slider.input_value() == '0'
    return n


inventory = [structure(appendix) for appendix in appendices]
print(json.dumps(inventory), flush=True)
rows = []
if len(sys.argv) > 3:
    for line in Path(sys.argv[3]).read_text().splitlines():
        if line.startswith("{'appendix': "):
            rows.append(ast.literal_eval(line))
    completed = {row['appendix'] for row in rows}
    assert all(sum(row['appendix'] == letter for row in rows) == 4 for letter in completed)
    assert all(row['formulas'] == item['formulas']
               for row in rows for item in inventory if item['appendix'] == row['appendix'])
else:
    completed = set()
with serve(docs) as base, sync_playwright() as pw:
    with launch(pw) as browser:
        for appendix, record in zip(appendices, inventory):
            num = appendix['letter']
            if num in completed:
                continue
            for width in (1280, 768, 390, 320):
                page = browser.new_page(viewport={'width': width, 'height': 950})
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error'
                        and not msg.location.get('url', '').endswith('/favicon.ico') else None)
                assert page.goto(base).ok
                page.get_by_role('link', name=f'Appendix {num}:', exact=False).press('Enter')
                assert page.url in (f"{base}/appendices/{appendix['slug']}/index.html", f"{base}/appendices/{appendix['slug']}/")
                page.wait_for_function("typeof window.renderExpandedMath === 'function'")
                disclosures = page.locator('main details').all()
                collapsed = 0
                for detail in disclosures:
                    if detail.get_attribute('open') is None:
                        body = detail.locator(':scope > :not(summary)').first
                        assert not body.is_visible()
                        detail.locator('summary').press('Enter')
                        assert detail.get_attribute('open') is not None and body.is_visible()
                        collapsed += 1
                page.evaluate('window.renderExpandedMath()')
                assert not page.locator('mjx-merror').count()
                count = page.locator('main mjx-container').count()
                assert count == record['formulas'], (num, width, count, record['formulas'])
                assert not (raw := recover_raw(page)), (num, width, raw)
                assert page.evaluate('document.documentElement.scrollWidth') <= width + 1, (num, width, 'expanded')
                count_sliders = controls(page)
                if width == 390:
                    target = page.locator('main figure').first
                    if not target.count():
                        target = page.locator('main section').first
                    target.screenshot(path=out / f'app{num}-390.png', animations='disabled')
                for detail in disclosures:
                    detail.locator('summary').press('Enter')
                    assert detail.get_attribute('open') is None
                assert page.evaluate('document.documentElement.scrollWidth') <= width + 1, (num, width, 'collapsed')
                assert not errors, (num, width, errors)
                row = dict(appendix=num, width=width, chromium=browser.version, formulas=count,
                           opened_with_keyboard=collapsed, sliders=count_sliders, browser_errors=errors, raw_tex=raw)
                rows.append(row)
                print(row, flush=True)
                page.close()
(out / 'reader.json').write_text(json.dumps(dict(inventory=inventory, pages=rows), indent=2) + '\n')
