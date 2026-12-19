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


def part_figure(part):
    picture = '<img src="cube.svg" alt="Cube outline">'
    if "thumbnail" in part:
        picture = f'''<img class="initial" src="cube.svg" alt="Cube outline">
            <img class="later" src="{escape(part["thumbnail"])}" alt="{escape(part["alt"])}">'''
    if part["status"] == part["later"]:
        style = "known failed" if part.get("error") else "known"
        status = f'<p class="{style}">{escape(part["status"])}</p>'
    else:
        style = "later ready" if "thumbnail" in part else "later"
        status = f'''<p class="status pending">{escape(part["status"])}</p>
          <p class="{style}">{escape(part["later"])}</p>'''
    return f'''<figure>
          <div class="tile">{picture}</div>
          <figcaption>{escape(part["name"])}</figcaption>
          {status}
        </figure>'''


def preview_map(entries):
    by_slug = {entry["slug"]: entry for entry in entries}
    study = json.loads((SOURCE / "previews.json").read_text())
    study["url"] = URL + "previews/"
    groups = []
    for section in study["groups"]:
        links = []
        for item in section["terms"]:
            entry = by_slug[item["slug"]]
            entry["map"] = study["url"]
            entry["connections"] = [
                dict(question=question, slug=slug, term=by_slug[slug]["term"], url=by_slug[slug]["url"])
                for slug, question in item.pop("links").items()
            ]
            item.update(term=entry["term"], url=entry["url"])
            links.append(f'''<li><a href="../#{item["slug"]}">{escape(item["term"])}</a>
            <p>{escape(item["note"])}</p></li>''')
        groups.append(f'<section><h2>{escape(section["question"])}</h2><ul>{"".join(links)}</ul></section>')
    example = study["example"]
    page = Template((SOURCE / "previews.html").read_text()).substitute(
        title=escape(study["title"]), groups="\n".join(groups), url=study["url"],
        parts="\n        ".join(map(part_figure, example["parts"])),
        first=escape(example["first"]), status=escape(example["status"]), later=escape(example["later"]))
    (SITE / "previews" / "index.html").write_text(page)
    return study


def connections(entry):
    if "connections" not in entry:
        return ""
    links = "".join(
        f'<a href="#{link["slug"]}">{escape(link["question"])} <b>{escape(link["term"])}</b></a>'
        for link in entry["connections"]
    )
    return f'''
  <nav class="connections" aria-label="Related terms">
    <a href="previews/">Preview map</a><div>{links}</div>
  </nav>'''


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
  </div>{connections(entry)}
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
    study = preview_map(entries)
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
    data = {"definition": DEFINITION, "url": URL, "entries": entries, "maps": [study]}
    (SITE / "index.html").write_text(html)
    (SITE / "glossary.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    build()
