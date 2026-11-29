"""Exercise a synthetic appendix through the real build and browser gate."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from browser import launch, serve

ROOT = Path(__file__).resolve().parents[1]


def parse(path):
    return BeautifulSoup(path.read_text(), "html.parser")


with TemporaryDirectory() as directory:
    root = Path(directory)
    for name in ("assets", "src"):
        shutil.copytree(ROOT / name, root / name)
    shutil.copy2(ROOT / "build.py", root / "build.py")
    manifest_path = root / "src/manifest.json"
    chapter = {"number": 1, "title": "Chapter fixture", "slug": "fixture", "source": "fixture.html"}
    appendix = {"letter": "A", "title": "Appendix fixture", "slug": "a-fixture", "source": "fixture-a.html"}
    manifest_path.write_text(json.dumps({"author": "UM Chanpiset", "chapters": [chapter], "appendices": [appendix]}))
    (root / "src/fixture.html").write_text(
        '<section id="chapter-fixture"><h2>Chapter fixture</h2>'
        '<div class="definition"><h3>Definition 1.1</h3></div>'
        '<div class="theorem"><h3>Proposition 1.1</h3></div>'
        '<p>Definition 1.1, Proposition 1.1, and Example 1.1 have distinct meanings.</p>'
        '<p>See Theorem A.1 and Equation A.2.</p></section>'
    )
    (root / "src/fixture-a.html").write_text(
        r'<section id="appendix-fixture"><h2>Appendix fixture</h2>'
        r'<div class="theorem"><h3 id="fixture-theorem">Theorem A.1</h3><p>See Proposition 1.1.</p>'
        r'<details><summary>Proof</summary><div class="display-math">\[1=1\tag{A.2}\]</div></details>'
        r'</div><p>See Theorem A.1.</p></section>'
    )
    subprocess.run([sys.executable, "build.py"], cwd=root, check=True)
    docs = root / "docs"
    chapter_url = "chapters/fixture/index.html"
    appendix_url = "appendices/a-fixture/index.html"
    assert parse(docs / "index.html").find("a", href=appendix_url)
    chapter_page = parse(docs / chapter_url)
    assert chapter_page.find("a", href="#definition-1-1").get_text() == "Definition 1.1"
    assert chapter_page.find("a", href="#result-1-1").get_text() == "Proposition 1.1"
    assert not chapter_page.find("a", string="Example 1.1")
    assert chapter_page.find("a", href=f"../../{appendix_url}#fixture-theorem")
    assert chapter_page.find("a", href=f"../../{appendix_url}#eq-A-2")
    appendix_page = parse(docs / appendix_url)
    assert appendix_page.find("a", href=f"../../{chapter_url}#result-1-1")
    assert appendix_page.find("a", href="#appendix-fixture")
    assert appendix_page.find("a", href="#fixture-theorem")
    assert appendix_page.find(id="eq-A-2")
    assert "Appendix A" in appendix_page.header.get_text()
    index = (docs / "assets/search-index.js").read_text()
    assert f"{appendix_url}#fixture-theorem" in index
    with serve(docs) as base, sync_playwright() as playwright:
        browser = launch(playwright)
        page = browser.new_page()
        page.goto(f"{base}/{chapter_url}")
        page.locator("#search").fill("Appendix fixture")
        page.locator("#search-results a").first.click()
        assert page.url == f"{base}/{appendix_url}#appendix-fixture"
        page.get_by_role("link", name="Proposition 1.1").click()
        assert page.url == f"{base}/{chapter_url}#result-1-1"
        browser.close()
    (root / "audits").mkdir()
    subprocess.run([sys.executable, str(ROOT / "tests/all_chapters.py")],
                   env={**os.environ, "TEXTBOOK_TEST_ROOT": str(root)}, check=True)
    results = json.loads((root / "audits/all-chapters-results.json").read_text())
    assert {row["width"] for row in results if row["unit"] == "A"} == {1280, 768, 390, 320}

print("Appendix build, contents, references, search index and browser coverage passed")
