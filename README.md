# derekbreden.com

[derekbreden.com](https://derekbreden.com), and the server that answers for it.

| Folder | What it holds |
| --- | --- |
| [`site/`](site) | Derek’s projects and a short, illustrated story about his work with AI. The machines serve this folder as it stands on `main`. |
| [`portfolio/`](portfolio) | The [project list](portfolio/sites.toml), page templates, original artwork and [gallery builder](portfolio/build.py). |
| [`grail/`](grail) | The notebook at [derekbreden.com/grail](https://derekbreden.com/grail): a plain notebook's 240 pages, drawn by a programmatic pen one page after another, and the script that writes `site/grail/`. |
| [`idioms/`](idioms/AGENTS.md) | [Design idioms](https://derekbreden.com/idioms/) pairs interfaces to illustrate a similarity or contrast. The [glossary data](https://derekbreden.com/idioms/glossary.json) includes a direct link to each example. |
| [`door/`](door) | The Rust program that answers for derekbreden.com and the other sites, records every request, and serves a private analysis site over those records at [door.derekbreden.com](https://door.derekbreden.com). |

## The gallery

Edit [the list](portfolio/sites.toml) in display order. Each project has a permanent
artwork key, a destination and one or more categories. [The builder](portfolio/build.py)
pairs each key with its illustration. It writes the gallery and all seven scenes
into one HTML file. With JavaScript on, the scenes play in a dialog. Without it,
the same link opens them in reading order.

```sh
python3 portfolio/build.py
```

The regular build needs Python 3.11 or newer and the files in this repository.
The layout, typography and controls live in [the stylesheet](site/style.css)
and [the player](site/portfolio.js). Fonts, artwork and photos load from this site.

- After changing the pixel art, run `python3 portfolio/art/studio.py` with Pillow
  to draw both rooms and the sharing image, then build the gallery.
- To refresh the book covers, product views and camera stills from the original
  projects, use `python3 portfolio/build.py --refresh`. [The reproductions](portfolio/photograph.py)
  use sibling checkouts, Git history, ImageMagick and Poppler’s `pdftoppm`.
  The December 5 test photos come from the [three-print comparison](https://github.com/derekbreden/homesodamachine/tree/66ab4f655093aba85e9345e6c205258256015611/hardware/print-tests/collet-press-ramp-comparison/prints/2026-12-05-mark2).
