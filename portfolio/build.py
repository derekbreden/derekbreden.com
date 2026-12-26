#!/usr/bin/env python3
"""Build the self-contained gallery from sites.toml, the two rooms and the artwork."""

import argparse
from html import escape
from pathlib import Path
import tomllib
from urllib.parse import urlsplit

from digest import build_digest

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "site"

PROJECT = """<li data-shelves="{categories}">
  <a class="project {id}" href="{url}" target="_blank" rel="noopener">
    <span class="print" role="img" aria-label="{alt}">
      <span class="art" aria-hidden="true">{art}</span>
    </span>
    <span class="title">{name}<svg width="19" height="19" aria-hidden="true"><use href="#out"/></svg></span>
    <span class="description">{about}</span>
    <span class="details"><span>{medium}</span> <span>{address}</span></span>
  </a>
</li>"""

# Each piece is a different object. Keep the original cover, photographed model
# or drawing separate from the paper, glass and other surfaces around it.
def artwork(key):
    def photo(name, style="", lazy=True):
        load = ' loading="lazy"' if lazy else ''
        return f'<img class="{style}" src="thumbs/{name}.webp" alt=""{load}>'

    def book(name, lazy=True):
        return f'<span class="book {name}">{photo(name, lazy=lazy)}</span>'

    if key == "words":
        return book("here", False) + book("dark", False)
    if key in {"polite", "metaphor"}:
        return book(key)
    if key == "bomcad":
        return photo(key)
    if key == "gametable":
        return photo("dinner") + photo("game", "change")
    if key == "film":
        return photo("reply") + photo("film", "change")
    if key == "grail":
        return ('<span class="notebook"><img loading="lazy" src="grail/pages/002.svg" alt="">'
                '<img loading="lazy" src="grail/pages/003.svg" alt=""></span>')
    if key == "idioms":
        return "".join(
            f'<img loading="lazy" src="idioms/diorama/{state}.svg" class="{state}" alt="">'
            for state in ("changed", "preview")
        )
    return (HERE / "art" / f"{key}.svg").read_text().strip()


def card(project):
    data = {key: escape(value) for key, value in project.items() if key != "categories"}
    url = urlsplit(project["url"])
    return PROJECT.format(**data, art=artwork(project["id"]),
                          categories=escape(" ".join(project["categories"])),
                          address=escape(url.netloc or "derekbreden.com" + url.path))


def build():
    projects = tomllib.loads((HERE / "sites.toml").read_text())["project"]
    categories = sorted({category for project in projects for category in project["categories"]})
    filters = "".join(
        f'<button data-filter="{escape(value)}" aria-pressed="{str(value == "all").lower()}">'
        f'<svg width="22" height="22" aria-hidden="true"><use href="#tab-{escape(value.lower())}"/></svg>'
        f'{escape(value.capitalize())}</button>'
        for value in ["all", *categories]
    )
    page = (HERE / "front.html").read_text().format(
        digest=build_digest(), count=len(projects), filters=filters, projects="\n".join(map(card, projects)),
        tabs=(HERE / "art/tabs.svg").read_text().strip(),
        desk=(SITE / "art/desk.svg").read_text().strip(),
        table=(SITE / "art/table.svg").read_text().strip(),
        studio=(HERE / "studio.html").read_text().format(loop=(SITE / "art/loop.svg").read_text().strip()),
    )
    (SITE / "index.html").write_text(page)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="also reproduce thumbnails from neighboring checkouts")
    if parser.parse_args().refresh:
        from photograph import refresh
        refresh()
    build()
