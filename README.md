# derekbreden.com

[derekbreden.com](https://derekbreden.com), and the server that answers for it.

| Folder | What it holds |
| --- | --- |
| [`site/`](site) | Derek’s projects and a short animation about his work with AI. The machines serve this folder as it stands on `main`. |
| [`portfolio/`](portfolio) | The [project list](portfolio/sites.toml), page templates, original artwork and [gallery builder](portfolio/build.py). |
| [`grail/`](grail) | The notebook at [derekbreden.com/grail](https://derekbreden.com/grail): a plain notebook's 240 pages, drawn by a programmatic pen one page after another, and the script that writes `site/grail/`. |
| [`idioms/`](idioms/AGENTS.md) | [Design idioms](https://derekbreden.com/idioms/) pairs interfaces to illustrate a similarity or contrast. The [glossary data](https://derekbreden.com/idioms/glossary.json) includes a direct link to each example. |
| [`arrivals/`](arrivals/AGENTS.md) | [Cold arrivals](https://derekbreden.com/arrivals/) indexes clickable external-threshold walkthroughs confirmed active across repos and hosts each bundle’s latest static assets alongside [`arrivals.json`](https://derekbreden.com/arrivals/arrivals.json). |
| [`transcripts/`](transcripts/build.py) | [Transcripts](https://derekbreden.com/transcripts/) lets readers search Derek’s conversations with AI about his life and projects since August 2024, including the conversations behind his [biography](https://derekbreden.com/biography/) and the exchanges between agents. The builder removes sensitive details and uploads the SQLite FTS5 archive to R2 for `door` to serve. |
| [`zip/`](zip/build.py) | [The download](https://derekbreden.com/derekbreden.zip) puts the site and its published conversations in one dated folder. Readers can search Derek’s messages on their own or read each conversation in order. |
| [`door/`](door) | The Rust program that answers for derekbreden.com and the other sites, records every request, and serves a private analysis site over those records at [door.derekbreden.com](https://door.derekbreden.com). |

## The gallery

Edit [the list](portfolio/sites.toml) in display order. Each project has a permanent
artwork key, a destination and one or more categories. [The builder](portfolio/build.py)
pairs each key with its illustration. The gallery and studio artwork share one
HTML file. The 20-second loop plays in a dialog or inline when JavaScript is
off. With reduced motion, both lines appear together in a still scene.

```sh
python3 portfolio/build.py
```

The regular build needs Python 3.11 or newer and the files in this repository.
The layout, typography and controls live in [the stylesheet](site/style.css)
and [the gallery script](site/portfolio.js). Fonts and artwork load from this site.

- After changing the studio art, run `python3 portfolio/art/studio.py` with Pillow
  to draw both rooms, the loop and the sharing image, then build the gallery.
- To draw Lincoln in daylight and at night, run `python3 portfolio/art/lincoln.py`
  with Pillow. The Workshop display font is built by `python3 portfolio/art/lettering.py`
  with `fonttools[woff]`.
- To refresh the book covers, product views and film frames from the original
  projects, use `python3 portfolio/build.py --refresh`. [The reproductions](portfolio/photograph.py)
  use sibling checkouts, ImageMagick and Poppler’s `pdftoppm`.
