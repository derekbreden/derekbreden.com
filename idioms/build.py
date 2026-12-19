"""Publish the illustrated glossary and its text equivalent from the same entries."""

import json
from html import escape
from pathlib import Path
from runpy import run_path
from string import Template
from xml.etree import ElementTree

SOURCE = Path(__file__).resolve().parent
SITE = SOURCE.parent / "site" / "idioms"
URL = "https://derekbreden.com/idioms/"
DEFINITION = ("A design idiom pairs two interfaces with one observation about "
              "what they share or how they differ.")


def custom_demo(entry, folder, dest):
    a, b = entry["interfaces"]
    assets = {file.stem: file.read_text().strip() for file in folder.glob("*.svg")}
    preview = Template(assets.pop("preview")).substitute(assets)
    caption = ElementTree.fromstring(preview).findtext("{*}title")
    (dest / "preview.svg").write_text(preview + "\n")
    demo = Template((folder / "demo.html").read_text()).substitute(
        first=escape(a["name"]), second=escape(b["name"]), **assets)
    return demo, caption


def paired_demo(entry, folder, dest):
    slug = entry["slug"]
    draw = run_path(str(folder / "draw.py"))["draw"]
    initial, changed = entry["states"]
    images = ("preview.svg", "changed.svg")
    titles = []
    for state, filename in enumerate(images):
        title = " ".join(side[state] for side in entry["captions"])
        titles.append(title)
        panels = "".join(
            f'<svg x="{side * 320}" width="320" height="240">{draw(side, bool(state))}</svg>'
            for side in (0, 1)
        )
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 240" width="640" height="240">\n'
               f'  <title>{escape(title)}</title>\n  {panels}\n</svg>\n')
        (dest / filename).write_text(svg)
    figures = []
    for side, interface in enumerate(entry["interfaces"]):
        views = "".join(
            f'<div class="view"><img src="{slug}/{filename}" alt="" loading="lazy" width="320" height="240">'
            f'<p>{escape(entry["captions"][side][state])}</p></div>'
            for state, filename in enumerate(images)
        )
        figures.append(f'<figure><figcaption>{escape(interface["name"])}</figcaption>{views}</figure>')
    return f'''<div class="pair">
    <div class="experiment">
      <h3 id="{slug}-question">{escape(entry["question"])}</h3>
      <div class="switch" role="radiogroup" aria-labelledby="{slug}-question">
        <label><input type="radio" name="{slug}-state" value="initial" checked><span>{escape(initial)}</span></label>
        <label><input type="radio" name="{slug}-state" value="changed"><span>{escape(changed)}</span></label>
      </div>
    </div>
    <div class="examples" aria-live="polite">{''.join(figures)}</div>
  </div>''', titles[0]


def render(entry):
    slug = entry["slug"]
    folder = SOURCE / slug
    dest = SITE / slug
    dest.mkdir(exist_ok=True)
    demonstrate = paired_demo if "states" in entry else custom_demo
    demo, caption = demonstrate(entry, folder, dest)
    module = f' data-module="./{slug}/demo.js"' if (dest / "demo.js").exists() else ""
    term = escape(entry["term"])
    return f'''<article id="{slug}" aria-labelledby="{slug}-name">
<details{module}>
  <summary class="word">
    <h2 id="{slug}-name"><dfn>{term}</dfn></h2>
    <span class="definition">{escape(entry["definition"])}</span>
    <img class="preview" src="{slug}/preview.svg" width="334" height="128" loading="lazy"
         alt="{escape(caption)}">
    <svg class="chevron" width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true">
      <path d="M5 9l7 7 7-7" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
  </summary>
  {demo.strip()}
  <div class="reading">
    <p>{escape(entry["observation"])}</p>
    <p>{escape(entry["implication"])}</p>
  </div>
  <div class="entry-actions">
    <a href="#{slug}" aria-label="Link to {term}"><svg width="17" height="17" aria-hidden="true"><use href="#link"/></svg>Link to entry</a>
    <button type="button">Collapse <span aria-hidden="true">↑</span></button>
  </div>
</details>
</article>'''


def build():
    entries = []
    for path in SOURCE.glob("*/entry.json"):
        slug = path.parent.name
        entry = dict(json.loads(path.read_text()), slug=slug, url=URL + "#" + slug,
                     preview=URL + slug + "/preview.svg")
        if "states" in entry:
            entry["changed"] = URL + slug + "/changed.svg"
        entries.append(entry)
    entries.sort(key=lambda entry: entry["term"].casefold())
    styles = []
    for entry in entries:
        folder = SITE / entry["slug"]
        if (folder / "demo.css").exists():
            styles.append(f'<link rel="stylesheet" href="{folder.name}/demo.css">')
    html = Template((SOURCE / "glossary.html").read_text()).substitute(
        definition=escape(DEFINITION), url=URL,
        styles="\n".join(styles),
        articles="\n".join(map(render, entries)),
    )
    data = {"definition": DEFINITION, "url": URL, "entries": entries}
    (SITE / "index.html").write_text(html)
    (SITE / "glossary.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    build()
