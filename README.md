# derekbreden.com

[derekbreden.com](https://derekbreden.com), and the server that answers for it.

| Folder | What it holds |
| --- | --- |
| [`site/`](site) | The front page: a gallery of books, apps and products, each opening its own site. The machines serve this folder as it stands on `main`. |
| [`portfolio/`](portfolio) | What the gallery is made from: [the list of sites](portfolio/sites.toml), and [the script](portfolio/build.py) that sorts them, photographs them and writes `site/`. |
| [`grail/`](grail) | The notebook at [derekbreden.com/grail](https://derekbreden.com/grail): a plain notebook's 240 pages, drawn by a programmatic pen one page after another, and the script that writes `site/grail/`. |
| [`idioms/`](idioms/AGENTS.md) | [Design idioms](https://derekbreden.com/idioms/) pairs interfaces to illustrate a similarity or contrast. The [glossary data](https://derekbreden.com/idioms/glossary.json) includes a direct link to each example. |
| [`door/`](door) | The Rust program that answers for derekbreden.com and the other sites, records every request, and serves a private analysis site over those records at [door.derekbreden.com](https://door.derekbreden.com). |

## The gallery

Sites are grouped as [`portfolio/sites.toml`](portfolio/sites.toml) lists them. Within a group
the most recently updated site comes first: a site was updated when any of its repositories
was last pushed to.

```sh
portfolio/build.py            # sort again and write the page
portfolio/build.py --shoot    # and photograph every site again
```

The script needs `gh`, Google Chrome and Pillow. Push `site/` and the machines serve it within
a minute.
