"""Build the static textbook from the published manifest."""
import html
import json
from pathlib import Path
import re
import shutil

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
NUMBER = r"(?:\d+|[A-H])\.\d+(?:\.\d+)*"
RESULT = r"Definition|Axiom|Theorem|Lemma|Proposition|Corollary|Result|Example|Remark"
RESULT_TYPES = {"Theorem", "Lemma", "Proposition", "Corollary", "Result"}


def build(root=ROOT):
    out = root / "docs"
    shutil.copytree(root / "assets", out / "assets", dirs_exist_ok=True)
    manifest = json.loads((root / "src/manifest.json").read_text())
    template = (root / "src/templates/chapter.html").read_text()
    pages = {}
    index = []
    references = {}
    for collection, unit_kind, key in (
        ("chapters", "Chapter", "number"),
        ("appendices", "Appendix", "letter"),
    ):
        for entry in manifest.get(collection, []):
            unit = str(entry[key])
            url = f"{collection}/{entry['slug']}/index.html"
            source = BeautifulSoup((root / "src" / entry["source"]).read_text(), "html.parser")
            nav = []
            for section in source.select("section[id]"):
                title = section.h2.get_text(" ", strip=True)
                href = "#" + section["id"]
                nav.append(f'<a href="{html.escape(href, quote=True)}">{html.escape(title)}</a>')
                index.append(dict(title=title, url=url + href, text=section.get_text(" ", strip=True)))
            for element in source.select(".theorem h3,.definition h3,.example h3,.remark h3,.display-math,.math-block"):
                text = element.get_text(strip=True)
                if {"display-math", "math-block"} & set(element.get("class", [])):
                    match = re.search(r"\\tag\{(" + NUMBER + r")\}", text)
                    if not match:
                        continue
                    kind, number = "Equation", match[1]
                else:
                    match = re.match(r"(?:(" + RESULT + r")\s+)?(" + NUMBER + r")(?!\w|\.\d)", text)
                    if not match:
                        continue
                    kind, number = match[1] or "Result", match[2]
                prefix = "eq" if kind == "Equation" else "result" if kind in RESULT_TYPES else kind.lower()
                anchor = element.get("id") or f"{prefix}-{number.replace('.', '-')}"
                element["id"] = anchor
                references[unit, kind, number] = anchor
                if kind in RESULT_TYPES:
                    references.setdefault((unit, "Result", number), anchor)
                    if unit == "19" and number == "19.2" and text.startswith("19.2–19.3"):
                        references[(unit, "Result", "19.3")] = anchor
                index.append(dict(title=f"{kind} {number}", url=url + "#" + anchor, text=text))
            anchors = [element["id"] for element in source.select("[id]")]
            if len(anchors) != len(set(anchors)):
                raise ValueError(f"Duplicate IDs in {entry['source']}")
            if unit in pages:
                raise ValueError(f"Duplicate unit {unit}")
            label = f"{unit_kind} {unit}"
            pages[unit] = (url, label, entry["title"], source, nav)

    pattern = re.compile(r"\b(Equation|" + RESULT + r")\s+(" + NUMBER + r")(?!\w|\.\d)")
    for unit, (url, label, title, source, nav) in pages.items():
        for node in list(source.find_all(string=True)):
            if node.find_parent(["a", "script", "style", "h2", "h3"]) or node.find_parent(
                class_=lambda value: value in {"inline-math", "display-math", "math-block"}
            ):
                continue

            def link(match):
                kind, number = match.groups()
                target_unit = number.split(".")[0]

                def anchor_for(unit_id):
                    anchor = references.get((unit_id, kind, number))
                    if anchor is None and kind in RESULT_TYPES:
                        candidate = references.get((unit_id, "Result", number))
                        typed = any((unit_id, name, number) in references for name in RESULT_TYPES - {"Result"})
                        if not typed:
                            anchor = candidate
                    return anchor

                if anchor := anchor_for(unit):
                    href = "#" + anchor
                elif anchor := anchor_for(target_unit):
                    href = "../../" + pages[target_unit][0] + "#" + anchor
                else:
                    return match[0]
                return f'<a href="{html.escape(href, quote=True)}">{match[0]}</a>'

            updated = pattern.sub(link, html.escape(str(node)))
            if '<a href=' in updated:
                node.replace_with(BeautifulSoup(updated, "html.parser"))
        path = out / url
        path.parent.mkdir(parents=True, exist_ok=True)
        page = template.replace("{{TITLE}}", html.escape(title)).replace("{{ASSETS}}", "../../assets")
        page = page.replace("{{UNIT}}", label).replace("{{NAV}}", "".join(nav))
        path.write_text(page.replace("{{CONTENT}}", str(source)))

    (out / "assets/search-index.js").write_text("window.BOOK_INDEX=" + json.dumps(index) + ";")
    build_index(out, manifest["author"], pages)


def build_index(out, author, pages):
    parts=[('Mathematical foundations',['Measure theory','Lebesgue integration','Probability spaces','Modes of convergence','Conditional expectation','Stochastic processes']),('Brownian motion',['Random walks','Brownian construction','Path regularity','Markov properties','Brownian martingales']),('Stochastic calculus',['Stochastic integration','Itô formula','Stochastic differential equations','Classical SDEs','Numerical methods','Changes of measure']),('Partial differential equations',['Markov semigroups','Brownian motion and the heat equation','Kolmogorov equations','Elliptic PDEs','Feynman–Kac']),('Natural systems',['Statistical physics','Random transitions','Population biology','Biological transport']),('Mathematical finance',['Market models','Arbitrage and replication','Black–Scholes theory','Advanced models'])]
    def unit_link(unit, fallback):
        page = pages.get(unit)
        if page is None:
            return html.escape(fallback) + " <small>Planned</small>"
        url, label, title, *_ = page
        return f'<a href="{html.escape(url, quote=True)}">{label}: {html.escape(title)}</a>'

    rows = []
    number = 0
    for title, chapters in parts:
        rows.append(f"<section><h2>{html.escape(title)}</h2><ol>")
        for chapter in chapters:
            number += 1
            rows.append(f'<li value="{number}">{unit_link(str(number), chapter)}</li>')
        rows.append("</ol></section>")
    rows.append('<section><h2>Appendices</h2><ol type="A">')
    names = ("Real analysis", "Functional analysis", "ODEs", "PDEs",
             "Numerical analysis", "Advanced Brownian motion", "Notation", "Reproducibility")
    for letter, name in zip("ABCDEFGH", names):
        rows.append(f"<li>{unit_link(letter, name)}</li>")
    rows.append("</ol></section>")
    (out / "index.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width"><title>Stochastic Analysis</title>'
        '<link rel="stylesheet" href="assets/style.css">'
        '<main style="max-width:760px;margin:40px auto;padding:20px">'
        '<h1>Stochastic Analysis</h1><p>' + html.escape(author) + '</p>'
        '<p>From Measure Theory to Brownian Motion, Differential Equations and Applications</p>'
        + "".join(rows) + "</main></html>"
    )


if __name__ == "__main__":
    build()
