"""Run the existing browser assertions against the deployed, source-pinned Pages site."""

from contextlib import contextmanager
from hashlib import sha256
import json
from pathlib import Path
import runpy
import sys
from urllib.parse import urlsplit
from urllib.request import urlopen

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[2]
base, revision, suite = sys.argv[1:4]
base = base.rstrip('/')
evidence = root / 'final-hosted'
evidence.mkdir(exist_ok=True)
sys.path.insert(0, str(root / 'tests'))
import browser

assert base == 'https://chanpiset-dev.github.io/stochastic-analysis-preview'


def fetch(path):
    with urlopen(f'{base}/{path}', timeout=30) as response:
        assert response.status == 200 and response.url.startswith(base + '/'), response.url
        return response.read()


def check_revision():
    assert fetch(f'source-revision.txt?rev={revision}').decode().strip() == revision


@contextmanager
def hosted(_directory):
    yield base


def run_existing(path, *arguments):
    sys.argv = [path, *map(str, arguments)]
    runpy.run_path(str(root / path), run_name='__main__')


def check_site():
    from bs4 import BeautifulSoup

    manifest = json.loads((root / 'src/manifest.json').read_text())
    paths = {f'{collection}/{item["slug"]}/index.html'
             for collection in ('chapters', 'appendices') for item in manifest[collection]}
    assert len(paths) == 38
    landing = BeautifulSoup(fetch('index.html'), 'html.parser')
    assert {a['href'] for a in landing.select('main li a')} == paths
    expected = json.loads((root / 'audits/global-review/batch-e/source-bindings.json').read_text())
    hashes = expected['built_unit_hashes']
    for filename, digest in hashes.items():
        assert sha256(fetch(filename.removeprefix('docs/'))).hexdigest() == digest, filename
    print(f'Hosted landing navigation covers 38 units. {len(hashes)} published artifact hashes match Batch E.')
    with sync_playwright() as playwright, browser.launch(playwright) as chromium:
        for width in (1280, 768, 390, 320):
            page = chromium.new_page(viewport={'width': width, 'height': 900})
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            assert page.goto(base + '/').ok
            assert page.locator('main li a').count() == 38
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
            page.get_by_role('link', name='Chapter 1:', exact=False).press('Enter')
            page.wait_for_url('**/chapters/01-measure-theory/index.html', wait_until='domcontentloaded')
            page.wait_for_function("typeof window.renderExpandedMath === 'function' && Array.isArray(window.BOOK_INDEX)")
            target = urlsplit(page.url).path
            assert target.endswith('/chapters/01-measure-theory/index.html'), target
            search = page.get_by_role('searchbox', name='Search textbook')
            search.fill('the feller property')
            hit = page.locator('#search-results a').filter(has_text='The Feller property').first
            hit.press('Enter')
            page.wait_for_url('**/chapters/18-markov-semigroups/index.html#feller', wait_until='domcontentloaded')
            page.wait_for_function("typeof window.renderExpandedMath === 'function'")
            assert page.url.endswith('/index.html#feller') and page.locator('#feller').is_visible()
            proof = page.locator('main details').filter(has=page.get_by_text('Proof', exact=True)).first
            assert proof.get_attribute('open') is None
            proof.locator('summary').press('Enter')
            assert proof.get_attribute('open') is not None
            page.evaluate('window.renderExpandedMath()')
            assert not page.locator('mjx-merror').count()
            proof.locator('summary').press('Enter')
            assert proof.get_attribute('open') is None
            assert not errors, errors
            page.screenshot(path=evidence / f'chapter18-{width}.png')
            page.close()
    print('Keyboard navigation, search, and proof disclosure passed at four widths.')


check_revision()
browser.serve = hosted
if suite == 'reader':
    check_site()
    run_existing('tests/all_chapters.py')
    results = root / 'audits/all-chapters-results.json'
    output = json.loads(results.read_text())
    assert len(output) == 152
    (evidence / 'all-units.json').write_text(results.read_text())
elif suite == 'playback':
    for batch in ('pa', 'pb', 'pc', 'pd'):
        run_existing(f'audits/pedagogical-review/batch-{batch}/check_playback.py', root)
    run_existing('audits/integration-batch2/check_routed.py', root, evidence, 20)
else:
    raise ValueError(suite)
check_revision()
