"""Publish the illustrated glossary and its text equivalent from the same entries."""

import json
from html import escape
from pathlib import Path
from runpy import run_path
from string import Template
from xml.etree import ElementTree

from ink import pair
import quiet_availability_art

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
    for file in folder.glob("*.html"):
        if file.name != "demo.html":
            assets[file.stem] = file.read_text().strip()
    demo = Template((folder / "demo.html").read_text()).substitute(
        first=escape(a["name"]), second=escape(b["name"]),
        question=escape(entry["question"]), **assets)
    return demo, caption


def illustration(dest, filename, panels, title):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 240" width="640" height="240">\n'
           f'  <title>{escape(title)}</title>\n  {panels}\n</svg>\n')
    (dest / filename).write_text(svg)


def paired_demo(entry, folder, dest):
    slug = entry["slug"]
    art = run_path(str(folder / "draw.py"))
    draw = art["draw"]
    initial, changed = entry["states"]
    images = ("initial.svg" if "thumbnail" in art else "preview.svg", "changed.svg")
    entry["initial"], entry["changed"] = (URL + slug + "/" + name for name in images)
    titles = []
    for state, filename in enumerate(images):
        title = " ".join(side[state] for side in entry["captions"])
        titles.append(title)
        panels = pair(draw(0, bool(state)), draw(1, bool(state)))
        illustration(dest, filename, panels, title)
    caption = titles[0]
    preview_state = entry.pop("preview_state", "initial")
    if "thumbnail" in art:
        panels, caption = art["thumbnail"]()
        illustration(dest, "preview.svg", panels, caption)
    elif preview_state == "changed":
        entry["preview"] = entry["changed"]
        caption = titles[1]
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
  </div>''', caption


def part_figure(part, pictures):
    def view(state, icon, label=""):
        art = f'<img src="{icon}.svg" alt="{escape(pictures[icon])}">'
        if icon == "loading":
            art += '<img class="partial" src="bracket.svg" alt="">'
        caption = f'<span>{escape(label)}</span>' if label else ""
        return f'''<figure class="{state} {icon}">
          <div class="tile">{art}</div>
          <figcaption>{escape(part["name"])}{caption}</figcaption>
        </figure>'''

    return "\n        ".join([
        view("first", "cube"),
        view("status", part["icon"], part["status"]),
        view("later", part["result"], part["later"]),
    ])


def populate_map_groups(study, entries):
    by_slug = {entry["slug"]: entry for entry in entries}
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
            links.append(f'''<li><a href="../#{item["slug"]}">
            <img src="../{entry["preview"].removeprefix(URL)}" loading="lazy" width="640" height="240" alt="">
            {escape(item["term"])}</a>
            <p>{escape(item["note"])}</p></li>''')
        groups.append(f'<section><h2>{escape(section["question"])}</h2><ul>{"".join(links)}</ul></section>')
    return groups


def preview_map(entries):
    study = json.loads((SOURCE / "previews.json").read_text())
    study["url"] = URL + "previews/"
    groups = populate_map_groups(study, entries)
    example = study["example"]
    page = Template((SOURCE / "previews.html").read_text()).substitute(
        title=escape(study["title"]), groups="\n".join(groups), url=study["url"],
        parts="\n        ".join(part_figure(part, example["pictures"]) for part in example["parts"]),
        first=escape(example["first"]), status=escape(example["status"]), later=escape(example["later"]))
    (SITE / "previews" / "index.html").write_text(page)
    return study


def quiet_availability_map(entries):
    study = json.loads((SOURCE / "quiet-availability.json").read_text())
    study["url"] = URL + "quiet-availability/"
    groups = populate_map_groups(study, entries)
    dest = SITE / "quiet-availability"
    example = study["example"]
    quiet_availability_art.write_all(dest, example["states"])
    controls = "\n        ".join(
        f'<label><input type="radio" name="view" value="{item["id"]}"{" checked" if idx == 0 else ""}>'
        f'<span>{escape(item["label"])}</span></label>'
        for idx, item in enumerate(example["states"])
    )
    scenes = "\n        ".join(
        f'<figure class="scene {item["id"]}"><img src="{item["id"]}.svg" width="640" height="320" alt="{escape(item["alt"])}"></figure>'
        for item in example["states"]
    )
    notes = "\n        ".join(
        f'<p class="{item["id"]}">{escape(example[item["id"]])}</p>'
        for item in example["states"]
    )
    page = Template((SOURCE / "quiet-availability.html").read_text()).substitute(
        title=escape(study["title"]), groups="\n".join(groups), url=study["url"],
        controls=controls, scenes=scenes, notes=notes)
    (dest / "index.html").write_text(page)
    return study


def connections(entry, map_titles):
    if "connections" not in entry:
        return ""
    map_url = entry["map"]
    map_href = map_url.removeprefix(URL)
    map_label = f'{map_titles[map_url]} map'
    links = "".join(
        f'<a href="#{link["slug"]}">{escape(link["question"])} <b>{escape(link["term"])}</b></a>'
        for link in entry["connections"]
    )
    return f'''
  <nav class="connections" aria-label="Related terms">
    <a href="{map_href}">{escape(map_label)}</a><div>{links}</div>
  </nav>'''


def render(entry, demo, map_titles):
    slug = entry["slug"]
    dest = SITE / slug
    width, height = (640, 240) if "states" in entry else (334, 128)
    module = f' data-module="./{slug}/demo.js"' if (dest / "demo.js").exists() else ""
    term = escape(entry["term"])
    return f'''<article id="{slug}" aria-labelledby="{slug}-name">
<details{module}>
  <summary class="word">
    <h2 id="{slug}-name"><dfn>{term}</dfn></h2>
    <span class="definition">{escape(entry["definition"])}</span>
    <img class="preview" src="{entry["preview"].removeprefix(URL)}" width="{width}" height="{height}" loading="lazy"
         alt="{escape(entry["preview_alt"])}">
    <svg class="chevron" width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true">
      <path d="M5 9l7 7 7-7" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
  </summary>
  {demo.strip()}
  <div class="reading">
    <p>{escape(entry["observation"])}</p>
    <p>{escape(entry["implication"])}</p>
  </div>{connections(entry, map_titles)}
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
        entries.append(entry)
    entries.sort(key=lambda entry: entry["term"].casefold())
    styles = []
    demos = {}
    for entry in entries:
        slug = entry["slug"]
        folder = SITE / slug
        folder.mkdir(exist_ok=True)
        demonstrate = paired_demo if "states" in entry else custom_demo
        demos[slug], entry["preview_alt"] = demonstrate(entry, SOURCE / slug, folder)
        if (folder / "demo.css").exists():
            styles.append(f'<link rel="stylesheet" href="{folder.name}/demo.css">')
    maps = [preview_map(entries), quiet_availability_map(entries)]
    map_titles = {m["url"]: m["title"] for m in maps}
    html = Template((SOURCE / "glossary.html").read_text()).substitute(
        definition=escape(DEFINITION), url=URL,
        styles="\n".join(styles),
        articles="\n".join(render(e, demos[e["slug"]], map_titles) for e in entries),
    )
    data = {"definition": DEFINITION, "url": URL, "entries": entries, "maps": maps}
    (SITE / "index.html").write_text(html)
    (SITE / "glossary.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    build()
