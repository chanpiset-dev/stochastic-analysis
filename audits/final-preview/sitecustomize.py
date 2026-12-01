"""Capture the original generated-reader timeout without altering gate assertions."""

import json
from pathlib import Path
import sys

if Path(sys.argv[0]).name == 'generated.py':
    from playwright.sync_api import Browser, Locator, TimeoutError

    original_page = Browser.new_page
    original_fill = Locator.fill
    states = {}
    errors = {}

    def traced_page(browser, **kwargs):
        page = original_page(browser, **kwargs)
        errors[page] = []
        page.on('pageerror', lambda error: errors[page].append(str(error)))
        page.context.tracing.start(screenshots=True, snapshots=True)
        return page

    def traced_fill(locator, *args, **kwargs):
        try:
            return original_fill(locator, *args, **kwargs)
        except TimeoutError:
            page = locator.page
            if page in errors and page not in states:
                directory = Path('final-hosted')
                directory.mkdir(exist_ok=True)
                state = {'viewport': page.viewport_size, 'page_errors': errors[page]}
                try:
                    state.update(page.evaluate("""() => ({
                      ready: document.readyState,
                      labs: document.querySelectorAll('[data-lab]').length,
                      particleControls: [...document.querySelectorAll('[data-lab=particles] input')]
                        .map(input => ({type: input.type, label: input.getAttribute('aria-label')}))
                    })"""))
                finally:
                    states[page] = state
                    (directory / 'chapter19-startup.json').write_text(json.dumps(state, indent=2))
                    page.context.tracing.stop(path=directory / 'chapter19-timeout.zip')
            raise

    Browser.new_page = traced_page
    Locator.fill = traced_fill
