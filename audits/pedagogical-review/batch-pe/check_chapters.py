"""Validate rendered cross-unit chapter edits text, routes, figures and accessible controls."""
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
chapters = manifest['chapters']
cached = {}


def parse(path):
    if path not in cached:
        cached[path] = BeautifulSoup(path.read_text(), 'html.parser')
    return cached[path]


def structure(chapter):
    file = docs / 'chapters' / chapter['slug'] / 'index.html'
    raw = (stage / 'src' / chapter['source']).read_text()
    page = parse(file)
    expected = [html.unescape(m) for m in re.findall(r'\\\(.*?\\\)|\\\[.*?\\\]', raw, re.S)]
    actual = re.findall(r'\\\(.*?\\\)|\\\[.*?\\\]', page.main.get_text(), re.S)
    assert actual == expected, (chapter['number'], len(actual), len(expected))
    assert manifest['author'] not in page.main.get_text() and manifest['author'] not in page.title.get_text()
    ids = [node['id'] for node in page.select('[id]')]
    assert len(ids) == len(set(ids)), chapter['number']
    tags = re.findall(r'\\tag\{(\d+\.\d+)\}', raw)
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
    return dict(chapter=chapter['number'], formulas=len(expected), equation_tags=tags,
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


def check_sidebar(page, width, chapter):
    sidebar = page.locator('.layout > aside')
    contents = sidebar.locator('#nav')
    search = sidebar.get_by_role('searchbox', name='Search textbook')
    assert (contents.get_attribute('open') is None) == (width <= 760)
    if width <= 760:
        contents.locator('summary').press('Enter')
    local_section = contents.get_by_role('link').first
    assert local_section.is_visible()
    local_section.press('Enter')
    assert '#' in page.url
    assert (contents.get_attribute('open') is None) == (width <= 760)
    for query, matches in [('the feller property', True), ('zzq-no-result-xyz', False)]:
        search.fill(query)
        results = sidebar.locator('#search-results a')
        assert bool(results.count()) == matches
        for hit in results.all():
            assert '\\(' not in hit.inner_text()
    search.fill('the feller property')
    hit = sidebar.locator('#search-results a').filter(has_text='The Feller property').first
    assert hit.is_visible()
    assert hit.get_attribute('href').endswith('/index.html#feller')
    if chapter == 18:
        hit.press('Enter')
        assert page.url.endswith('#feller')
    search.fill('')
    assert not sidebar.locator('#search-results a').count()


def controls(page):
    figures = page.locator('main figure').all()
    n = 0
    for figure in figures:
        for slider in figure.get_by_role('slider').all():
            control = slider.get_attribute('id')
            output = figure.locator(f'output[for="{control}"]')
            assert output.is_visible(), control
            toggle = None
            if slider.is_disabled():
                assert control == 'ch03-dice-second'
                toggle = figure.locator('#ch03-dice-separate')
                toggle.press('Space')
                assert slider.is_enabled()
            original = slider.input_value()
            for key, bound in [('Home','min'), ('End','max')]:
                slider.press(key)
                assert float(slider.input_value()) == float(slider.get_attribute(bound)), control
                assert output.inner_text().strip(), control
            slider.fill(original)
            if toggle is not None:
                toggle.press("Space")
            n += 1
        assert figure.get_by_role('img').count(), figure.get_attribute('id')
    return n


selected = {int(value) for value in sys.argv[3:]}
if selected:
    chapters = [row for row in chapters if row['number'] in selected]
inventory = [structure(chapter) for chapter in chapters]
print(json.dumps(inventory), flush=True)
rows = []
with serve(docs) as base, sync_playwright() as pw:
    with launch(pw) as browser:
        for chapter, record in zip(chapters, inventory):
            num = chapter['number']
            for width in (1280, 768, 390, 320):
                page = browser.new_page(viewport={'width': width, 'height': 950})
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.on('console', lambda msg: errors.append(msg.text) if msg.type == 'error'
                        and not msg.location.get('url', '').endswith('/favicon.ico') else None)
                assert page.goto(base).ok
                page.get_by_role('link', name=f'Chapter {num}:', exact=False).press('Enter')
                assert page.url in (f"{base}/chapters/{chapter['slug']}/index.html", f"{base}/chapters/{chapter['slug']}/")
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
                check_sidebar(page, width, num)
                count_sliders = controls(page)
                if width == 390 and num in {12, 19, 29}:
                    page.locator('main figure, main [data-lab]').first.screenshot(path=out / f'ch{num:02}-390.png',
                                                                 animations='disabled')
                for detail in disclosures:
                    detail.locator('summary').press('Enter')
                    assert detail.get_attribute('open') is None
                assert page.evaluate('document.documentElement.scrollWidth') <= width + 1, (num, width, 'collapsed')
                assert not errors, (num, width, errors)
                row = dict(chapter=num, width=width, chromium=browser.version, formulas=count,
                           opened_with_keyboard=collapsed, sliders=count_sliders, browser_errors=errors, raw_tex=raw)
                rows.append(row)
                print(row, flush=True)
                page.close()
(out / 'reader.json').write_text(json.dumps(dict(inventory=inventory, pages=rows), indent=2) + '\n')
