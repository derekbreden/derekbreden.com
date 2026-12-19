"""Publish the illustrated glossary and its text equivalent from the same entries."""

import json
from html import escape
from pathlib import Path
from string import Template
from xml.etree import ElementTree

SOURCE = Path(__file__).resolve().parent
SITE = SOURCE.parent / "site" / "idioms"
URL = "https://derekbreden.com/idioms/"
DEFINITION = ("A design idiom pairs two interfaces with one observation about "
              "what they share or how they differ.")


def render(entry):
    slug = entry["slug"]
    folder = SOURCE / slug
    a, b = entry["interfaces"]
    assets = {file.stem: file.read_text().strip() for file in folder.glob("*.svg")}
    preview = Template(assets.pop("preview")).substitute(assets)
    caption = ElementTree.fromstring(preview).findtext("{*}title")
    dest = SITE / slug
    dest.mkdir(exist_ok=True)
    (dest / "preview.svg").write_text(preview + "\n")
    demo = Template((folder / "demo.html").read_text()).substitute(
        first=escape(a["name"]), second=escape(b["name"]), **assets)
    module = f' data-module="./{slug}/demo.js"' if (dest / "demo.js").exists() else ""
    term = escape(entry["term"])
    return f'''<article id="{slug}" aria-labelledby="{slug}-name">
<details{module}>
  <summary class="word">
    <h2 id="{slug}-name"><dfn>{term}</dfn></h2>
    <span class="definition">{escape(entry["definition"])}</span>
    <span class="preview" role="img" aria-label="{escape(caption)}">
      <img src="{slug}/preview.svg" width="167" height="128" loading="lazy" alt="">
      <img src="{slug}/preview.svg" width="167" height="128" loading="lazy" alt="">
    </span>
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
        entries.append(dict(json.loads(path.read_text()), slug=slug, url=URL + "#" + slug,
                            preview=URL + slug + "/preview.svg"))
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
