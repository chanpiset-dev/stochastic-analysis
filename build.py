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


def build(root=ROOT):
    out = root / "docs"
    shutil.copytree(root / "assets", out / "assets", dirs_exist_ok=True)
    manifest = json.loads((root / "src/manifest.json").read_text())
    template = (root / "src/templates/chapter.html").read_text()
    pages = {}
    index = []
    references = {}
    for collection, kind, key in (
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
            for element in source.select(".theorem h3,.definition h3,.example h3,.remark h3,.display-math"):
                equation = "display-math" in element.get("class", [])
                match = (
                    re.search(r"\\tag\{(" + NUMBER + r")\}", element.get_text())
                    if equation else
                    re.match(r"(?:(?:" + RESULT + r")\s+)?(" + NUMBER + r")(?!\w|\.\d)", element.get_text(strip=True))
                )
                if match:
                    prefix = "eq" if equation else "result"
                    anchor = element.get("id") or f"{prefix}-{match[1].replace('.', '-')}"
                    element["id"] = anchor
                    references[unit, prefix, match[1]] = anchor
                    index.append(dict(title=("Equation " if equation else "Result ") + match[1],
                                      url=url + "#" + anchor, text=element.get_text(" ", strip=True)))
            anchors = [element["id"] for element in source.select("[id]")]
            if len(anchors) != len(set(anchors)):
                raise ValueError(f"Duplicate IDs in {entry['source']}")
            if unit in pages:
                raise ValueError(f"Duplicate unit {unit}")
            label = f"{kind} {unit}"
            pages[unit] = (url, label, entry["title"], source, nav, set(anchors))

    pattern = re.compile(r"\b(Equation|" + RESULT + r")\s+(" + NUMBER + r")(?!\w|\.\d)")
    for unit, (url, label, title, source, nav, anchors) in pages.items():
        for node in list(source.find_all(string=True)):
            if node.find_parent(["a", "script", "style", "h2", "h3"]) or node.find_parent(
                class_=lambda value: value in {"inline-math", "display-math"}
            ):
                continue

            def link(match):
                number = match[2]
                target_unit = number.split(".")[0]
                prefix = "eq" if match[1] == "Equation" else "result"
                anchor = references.get((unit, prefix, number), f"{prefix}-{number.replace('.', '-')}")
                remote_anchor = references.get((target_unit, prefix, number))
                if anchor in anchors:
                    href = "#" + anchor
                elif remote_anchor:
                    href = "../../" + pages[target_unit][0] + "#" + remote_anchor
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
