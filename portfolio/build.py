#!/usr/bin/env python3
"""Writes ../site/, the front page of derekbreden.com, from sites.toml.

    portfolio/build.py            sort the sites and write the page; photograph any site
                                  that has no thumbnail yet
    portfolio/build.py --shoot    photograph every site again as well

A site's place in its group comes from GitHub: the latest push to any of its repositories,
read with `gh`. Thumbnails are taken by a headless Google Chrome with a profile of its own
and scaled with Pillow.
"""

import argparse
import html
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "site"
THUMBS = SITE / "thumbs"

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
# The window a site is photographed in, and the thumbnail kept: twice the width a card is
# drawn at, for sharp screens.
WINDOW = (1280, 800)
THUMB = (960, 600)

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Derek Bredensteiner</title>
<meta name="description" content="Books, apps and products by Derek Bredensteiner.">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="wrap">
<header>
<h1>Derek Bredensteiner</h1>
</header>
<main>
{groups}</main>
<footer>
<p>This site’s server records each page requested, and how the pointer moves and the page is scrolled on it, without keeping your IP address. It sets no cookies and loads nothing from other companies. <a href="/-/privacy">What this site records</a>.</p>
</footer>
</div>
</body>
</html>
"""

GROUP = """<section aria-labelledby="{id}">
<h2 id="{id}">{name}</h2>
<ul class="grid">
{cards}</ul>
</section>
"""

CARD = """<li><a class="card" href="{url}" target="_blank" rel="noopener">
<span class="shot"><img src="thumbs/{slug}.webp" width="{w}" height="{h}" alt="" loading="lazy"></span>
<span class="name">{name} <span class="host">{host}</span></span>
<span class="about">{about}</span>
</a></li>
"""


def slug_of(url: str) -> str:
    return urlsplit(url).hostname.split(".")[0]


def last_push(repos: list[str]) -> str:
    """The latest push to any of the repositories, as GitHub's UTC timestamp."""
    pushes = []
    for repo in repos:
        out = subprocess.run(
            ["gh", "api", f"repos/{repo}", "--jq", ".pushed_at"],
            check=True, capture_output=True, text=True,
        ).stdout.strip()
        pushes.append(out)
    return max(pushes)


def shoot(url: str, out: Path) -> None:
    from PIL import Image

    with tempfile.TemporaryDirectory() as work:
        raw = Path(work) / "shot.png"
        subprocess.run(
            [
                CHROME, "--headless=new", "--no-first-run", "--no-default-browser-check",
                f"--user-data-dir={work}/profile", "--hide-scrollbars",
                f"--window-size={WINDOW[0]},{WINDOW[1]}",
                # Lets a page's own loading and opening animation finish before the picture.
                "--virtual-time-budget=10000",
                f"--screenshot={raw}", url,
            ],
            check=True, capture_output=True, timeout=120,
        )
        image = Image.open(raw).convert("RGB").resize(THUMB, Image.LANCZOS)
        out.parent.mkdir(parents=True, exist_ok=True)
        image.save(out, "WEBP", quality=82, method=6)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--shoot", action="store_true", help="photograph every site again")
    args = parser.parse_args()

    groups = tomllib.loads((HERE / "sites.toml").read_text())["group"]
    sections = []
    for group in groups:
        sites = group["site"]
        for site in sites:
            site["slug"] = slug_of(site["url"])
            site["updated"] = last_push(site["repos"])
            thumb = THUMBS / f"{site['slug']}.webp"
            if args.shoot or not thumb.exists():
                print(f"photographing {site['url']}", file=sys.stderr)
                shoot(site["url"], thumb)
        sites.sort(key=lambda site: site["updated"], reverse=True)
        cards = "".join(
            CARD.format(
                url=html.escape(site["url"], quote=True),
                slug=site["slug"],
                w=THUMB[0],
                h=THUMB[1],
                name=html.escape(site["name"]),
                host=html.escape(urlsplit(site["url"]).hostname),
                about=html.escape(site["about"]),
            )
            for site in sites
        )
        sections.append(GROUP.format(id=group["name"].lower(), name=html.escape(group["name"]), cards=cards))
        print(group["name"])
        for site in sites:
            print(f"  {site['updated']}  {site['name']}")

    (SITE / "index.html").write_text(PAGE.format(groups="".join(sections)))
    # Thumbnails of sites no longer listed are removed.
    kept = {f"{site['slug']}.webp" for group in groups for site in group["site"]}
    for stale in THUMBS.glob("*.webp"):
        if stale.name not in kept:
            stale.unlink()
    return 0


if __name__ == "__main__":
    sys.exit(main())
