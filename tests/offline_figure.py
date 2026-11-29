"""Offline, network-free rendering harness for scientific figure control checks.

This purposely does not replace the full textbook MathJax, routed-page or CI gates.
"""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]

def in_memory_page(slug,number):
    html=(ROOT/f'docs/chapters/{slug}/index.html').read_text()
    css=(ROOT/'docs/assets/style.css').read_text()
    js=(ROOT/f'docs/assets/chapter{number:02}.js').read_text()
    html=re.sub(r'<link rel="stylesheet"[^>]*>',lambda _: '<style>'+css+'</style>',html)
    html=re.sub(r'<script(?: [^>]*)?>.*?</script>', '',html,flags=re.S)
    return html.replace('</body>','<script>'+js.replace('</script','<\\/script')+'</script></body>')

def assert_page_width(page,width):
    actual=page.evaluate('document.documentElement.scrollWidth')
    assert actual<=width+2,(width,actual)
