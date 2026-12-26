"""Publish one set of stories as an issue, individual links and a front-page feature."""
from datetime import date
from html import escape
from pathlib import Path
import re
import tomllib

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "site"
BASE = "https://derekbreden.com"
NAME = "Derek’s Digest"


def editions():
    for path in sorted((HERE / "editions").glob("*.toml"), reverse=True):
        issue = tomllib.loads(path.read_text())
        issue["date"] = date.fromisoformat(path.stem)
        issue["stamp"] = issue["date"].strftime("%B %-d, %Y")
        issue["url"] = f"digest/{path.stem}/"
        stories = issue["story"]
        slugs = [s["slug"] for s in stories]
        if len(slugs) != len(set(slugs)) or not all(re.fullmatch(r"[a-z0-9-]+", s) for s in slugs):
            raise ValueError(f"Check story links in {path.name}")
        for page, story in enumerate(stories, 2):
            story["page"] = page
            story["url"] = issue["url"] + story["slug"] + "/"
        yield issue


def lines(story):
    """One short paragraph per line, > for a passage set off from the narration."""
    for line in story["text"].strip().splitlines():
        if line == "[photos]":
            yield "photos", story["photos"]
        elif line:
            yield ("quote" if line.startswith("> ") else "p"), line.removeprefix("> ")


def emphasis(line, tag="em"):
    return re.sub(r"\*([^*]+)\*", rf"<{tag}>\1</{tag}>", escape(line))


def contents(issue, root="", current=None, anchors=False):
    links = []
    for s in issue["story"]:
        url = "#" + s["slug"] if anchors else root + s["url"]
        active = ' aria-current="page"' if s is current else ""
        links.append(f'<li><a href="{url}"{active}><span>{escape(s["title"])}</span>'
                     f'<i aria-hidden="true"></i><b aria-label="Page {s["page"]}">{s["page"]}</b></a></li>')
    return "\n".join(links)


def feature(issue):
    url = issue["url"]
    return f"""<section class="edition" aria-labelledby="issue-name">
  <a class="jacket" href="{url}" aria-label="Read {NAME}">
    <img src="{url}cover.jpg" alt="{escape(issue['cover_alt'])}" width="600" height="839" fetchpriority="high">
  </a>
  <div class="issue-info">
    <p class="issue-date">Latest issue <span>·</span> <time datetime="{issue['date']}">{issue['stamp']}</time></p>
    <h2 id="issue-name"><a href="{url}"><span class="sr">{NAME} · </span>{escape(issue["title"])}</a></h2>
    <div class="issue-links"><a class="read" href="{url}">Read the issue <span aria-hidden="true">→</span></a>
    <a href="{url}digest.pdf">PDF <span aria-hidden="true">↓</span></a></div>
  </div>
  <ul class="issue-stories">{contents(issue)}</ul>
</section>"""


def paragraphs(story, media):
    out = []
    quoting = False
    for kind, line in lines(story):
        if (kind == "quote") != quoting:
            out.append("</blockquote>" if quoting else "<blockquote>")
            quoting = not quoting
        if kind == "photos":
            out.append('<div class="strip">')
            for photo in line:
                src = media + photo["file"]
                out.append(f'<figure><a href="{src}"><img src="{src}" alt="{escape(photo["alt"])}" '
                           f'loading="lazy" width="581" height="775"></a>'
                           f'<figcaption>{photo["time"]} p.m.</figcaption></figure>')
            out.append("</div>")
        else:
            out.append(f"<p>{emphasis(line)}</p>")
    if quoting:
        out.append("</blockquote>")
    return "\n".join(out)


def article(story, issue, root, single):
    stories = issue["story"]
    url = root + story["url"]
    n = story["page"] - 1
    heading = "h1" if single else "h2"
    next_link = '<a href="#top">Back to top ↑</a>'
    if single:
        if n < len(stories):
            following = stories[n]
            next_link = f'<a href="{root}{following["url"]}">{escape(following["title"])} →</a>'
        else:
            next_link = f'<a href="{root}{issue["url"]}">Full issue →</a>'
    return f"""<article id="{story['slug']}" aria-labelledby="title-{story['slug']}">
<div class="folio"><span>Page {story['page']}</span></div>
<{heading} id="title-{story['slug']}"><a href="{url}">{escape(story['title'])}</a></{heading}>
{paragraphs(story, root + issue['url'])}
<div class="turn"><a class="share" href="{url}">Story link</a>{next_link}</div>
</article>"""


def reader(issues, issue, single=None, latest=False):
    folder = "digest/" if latest else (single or issue)["url"]
    root = "../" * folder.count("/")
    url = issue["url"]
    canonical = BASE + "/" + (single or issue)["url"]
    title = escape(single["title"] if single else issue["title"]) + " · " + NAME
    description = escape(single["text"].splitlines()[0].replace("*", "") if single else issue["note"])
    archive = "".join(f'<a href="{root}{i["url"]}">{i["stamp"]}</a>' for i in issues if i is not issue)
    if archive:
        archive = f'<details><summary>Other issues</summary>{archive}</details>'
    heading = "p" if single else "h1"
    pages = "\n".join(article(s, issue, root, single) for s in ([single] if single else issue["story"]))
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="author" content="{escape(issue['credit'])}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:type" content="article">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}/{url}cover.jpg">
<meta property="og:image:alt" content="{escape(issue['cover_alt'])}">
<link rel="icon" href="{root}favicon.svg">
<link rel="stylesheet" href="{root}digest/reader.css">
<script defer src="{root}digest/reader.js"></script>
</head>
<body id="top">
<header><a href="{root}">← Derek Bredensteiner</a><a href="{root}{url}digest.pdf" download>Issue PDF ↓</a></header>
<div class="spread">
<aside>
  <{heading} class="masthead"><a href="{root}{url}">{NAME}</a></{heading}>
  <div class="dateline">No. {issue['number']} <span>·</span> <time datetime="{issue['date']}">{issue['stamp']}</time></div>
  <a class="jump" href="#contents">Contents ↓</a>
  <nav id="contents" aria-label="In this issue">
    <a href="{root}{url}"><img src="{root}{url}cover.jpg" alt="{escape(issue['cover_alt'])}" width="600" height="839"></a>
    <a class="issue" href="{root}{url}">{escape(issue['title'])}</a>
    <ul>{contents(issue, root, single, anchors=not single)}</ul>
  </nav>
{archive}
</aside>
<main>
{pages}
<footer><p>{escape(issue['note'])}</p><p>{escape(issue['credit'])}</p>
<a href="{root}{url}">Read the whole issue</a> · <a href="{root}words/">My words</a></footer>
</main>
</div>
</body>
</html>
"""
    dest = SITE / folder
    dest.mkdir(exist_ok=True, parents=True)
    (dest / "index.html").write_text(page)


def build_digest():
    issues = list(editions())
    for issue in issues:
        reader(issues, issue)
        for story in issue["story"]:
            reader(issues, issue, story)
    reader(issues, issues[0], latest=True)
    return feature(issues[0])
