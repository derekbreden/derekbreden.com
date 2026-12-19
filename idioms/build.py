"""Publish the illustrated glossary and its text equivalent from the same entries."""

import json
from html import escape
from pathlib import Path
from string import Template

SOURCE = Path(__file__).resolve().parent
SITE = SOURCE.parent / "site" / "idioms"
URL = "https://derekbreden.com/idioms/"
DEFINITION = ("A design idiom pairs two interfaces with one observation about "
              "what they share or how they differ.")


def render(entry):
    slug = entry["slug"]
    folder = SOURCE / slug
    a, b = entry["interfaces"]
    demo = Template((folder / "demo.html").read_text()).substitute(
        first=escape(a["name"]), second=escape(b["name"]),
        **{file.stem: file.read_text().strip() for file in folder.glob("*.svg")}
    )
    return f'''<article id="{slug}" aria-labelledby="{slug}-name">
  <header class="word">
    <h2 id="{slug}-name"><dfn>{escape(entry["term"])}</dfn><a href="#{slug}" aria-label="Link to {escape(entry["term"])}"><svg width="20" height="20" aria-hidden="true"><use href="#link"/></svg></a></h2>
    <p>{escape(entry["definition"])}</p>
  </header>
  {demo.strip()}
  <div class="reading">
    <p>{escape(entry["observation"])}</p>
    <p>{escape(entry["implication"])}</p>
  </div>
</article>'''


def build():
    entries = []
    for path in SOURCE.glob("*/entry.json"):
        slug = path.parent.name
        entries.append(dict(json.loads(path.read_text()), slug=slug, url=URL + "#" + slug))
    entries.sort(key=lambda entry: entry["term"].casefold())
    links = "".join(f'<a href="#{e["slug"]}">{escape(e["term"])}</a>' for e in entries)
    styles = []
    scripts = []
    for entry in entries:
        folder = SITE / entry["slug"]
        if (folder / "demo.css").exists():
            styles.append(f'<link rel="stylesheet" href="{folder.name}/demo.css">')
        if (folder / "demo.js").exists():
            scripts.append(f'<script type="module" src="{folder.name}/demo.js"></script>')
    html = Template((SOURCE / "glossary.html").read_text()).substitute(
        definition=escape(DEFINITION), url=URL,
        contents=f'<nav aria-label="Terms">{links}</nav>' if len(entries) > 1 else "",
        styles="\n".join(styles), scripts="\n".join(scripts),
        articles="\n".join(map(render, entries)),
    )
    data = {"definition": DEFINITION, "url": URL, "entries": entries}
    (SITE / "index.html").write_text(html)
    (SITE / "glossary.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    build()
