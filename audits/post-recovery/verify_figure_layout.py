"""Measure actual figure and lab geometry and expose missing evidence by unit."""
import json
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tests'))
from browser import launch, serve

manifest = json.loads((ROOT / 'src/manifest.json').read_text())
target = Path(sys.argv[1])
results = []

with serve(ROOT / 'docs') as base, sync_playwright() as playwright:
    with launch(playwright) as browser:
        page = browser.new_page(viewport={'width': 1280, 'height': 950}, reduced_motion='reduce')
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        for collection in ('chapters', 'appendices'):
            for unit in manifest[collection]:
                errors.clear()
                route = f'{base}/{collection}/{unit["slug"]}/'
                assert page.goto(route).ok
                layouts = []
                for width in (1280, 768, 390, 320):
                    page.set_viewport_size(dict(width=width, height=950))
                    info = page.evaluate("""async () => {
                        await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
                        const cards = [...document.querySelectorAll('main figure, main [data-lab]')];
                        const geometry = element => {
                            const r = element.getBoundingClientRect();
                            return {width: Math.round(r.width), left: Math.round(r.left),
                                right: Math.round(r.right), height: Math.round(r.height)};
                        };
                        return cards.map((card, index) => ({
                            id: card.id || card.dataset.lab || 'figure-' + (index + 1),
                            box: geometry(card),
                            visuals: [...card.querySelectorAll('svg,canvas,img')].filter(n =>
                                !n.closest('mjx-container') && !(n instanceof SVGElement && n.ownerSVGElement)
                                && n.getBoundingClientRect().width).map(geometry),
                            controls: [...card.querySelectorAll('input,select,button')].filter(n =>
                                n.getBoundingClientRect().width).map(n => ({
                                    name: n.id || n.getAttribute('aria-label') || n.textContent.trim(),
                                    type: n.type, disabled: n.disabled, box: geometry(n)
                                }))
                        }));
                    }""")
                    layouts.append(dict(width=width, figures=info))
                results.append(dict(unit=unit['slug'], browser=browser.version, errors=errors.copy(), layouts=layouts))
                target.write_text(json.dumps(results, indent=2) + '\n')
                print(unit['slug'], len(layouts[0]['figures']), 'figure and lab regions', flush=True)

failures = []
for unit in results:
    failures.extend((unit['unit'], error) for error in unit['errors'])
    for layout in unit['layouts']:
        for figure in layout['figures']:
            frame = figure['box']
            for box in (frame, *figure['visuals'], *(c['box'] for c in figure['controls'])):
                if box['left'] < frame['left'] - 2 or box['right'] > frame['right'] + 2 or box['right'] > layout['width'] + 2:
                    failures.append((unit['unit'], layout['width'], figure['id'], box))
assert not failures, failures
assert len(results) == 38
