"""What a page of the site says, as plain text that keeps its links and names its pictures.

It takes what is in `<main>` and knows only the plain markup these pages use. A folded part
(`<details>`) becomes a heading with its contents under it, so nothing is hidden.
"""

from __future__ import annotations

from html import unescape
from html.parser import HTMLParser
import re
from urllib.parse import urljoin

SKIP = {"head", "script", "style", "svg", "nav", "button", "template", "noscript"}
HEADINGS = {"h1": 1, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}
BLOCKS = {
    "address", "article", "aside", "blockquote", "dd", "div", "dl", "dt", "figcaption", "figure",
    "footer", "header", "li", "main", "ol", "p", "pre", "section", "summary", "ul",
}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "wbr"}
SPACE = re.compile(r"[ \t\r\n\f]+")


def quiet(tag: str, attr: dict) -> bool:
    """Whether this is there for the eye or the pointer and says nothing."""
    return tag in SKIP or attr.get("aria-hidden") == "true" or "hidden" in attr


class Page(HTMLParser):
    def __init__(self, url: str, picture):
        super().__init__(convert_charrefs=True)
        self.url = url
        # What to call a picture, given its full address.
        self.picture = picture
        self.blocks: list[str] = []
        self.line = ""
        self.skipping = 0
        self.stack: list[str] = []
        self.links: list[tuple[str, int]] = []
        self.quotes = 0
        self.lists: list[int | None] = []
        self.folds = 0
        self.heading = 0
        self.marker = ""
        self.above = ""
        self.linked = False
        self.main = False

    # ---- blocks

    def flush(self) -> None:
        text = re.sub(r" *\n *", "\n", self.line).strip()
        self.line = ""
        if not text:
            return
        if self.heading:
            text = "#" * self.heading + " " + " ".join(text.split("\n"))
        elif self.marker:
            pad = " " * len(self.marker)
            text = self.marker + text.replace("\n", "\n" + pad)
            self.marker = " " * len(self.marker)
        if self.quotes:
            text = "\n".join("> " + part for part in text.split("\n"))
        tight = bool(self.lists) and not self.heading
        self.blocks.append(("\n" if tight else "\n\n") + text)

    # ---- what the parser calls

    def handle_starttag(self, tag: str, attrs) -> None:
        attr = dict(attrs)
        if tag == "main":
            self.main = True
        if not self.main:
            return
        if tag not in VOID:
            self.stack.append(tag)
        if self.skipping or quiet(tag, attr):
            self.skipping += tag not in VOID
            return
        if tag in HEADINGS:
            self.flush()
            self.heading = min(6, HEADINGS[tag] + self.folds)
        elif tag == "summary":
            self.flush()
            self.heading = min(6, 1 + self.folds)
        elif tag == "strong" and self.stack[-2:] == ["summary", "strong"]:
            # A chapter's date, its name and a line about it. The name is the heading.
            self.above, self.line = self.line, ""
        elif tag == "figcaption":
            self.line += "\n"
        elif tag in BLOCKS:
            self.flush()
        if tag == "details":
            self.flush()
            self.folds += 1
        elif tag == "blockquote":
            self.quotes += 1
        elif tag == "ol":
            self.lists.append(1)
        elif tag == "ul":
            self.lists.append(None)
        elif tag == "li":
            step = self.lists[-1] if self.lists else None
            self.marker = "- " if step is None else f"{step}. "
            if step is not None:
                self.lists[-1] = step + 1
        elif tag == "br":
            self.line += " " if self.heading else "\n"
        elif tag == "hr":
            self.flush()
        elif tag == "img":
            where = self.picture(urljoin(self.url, attr.get("src") or ""))
            words = SPACE.sub(" ", attr.get("alt") or "").strip()
            if where and words:
                self.line += f"[Picture: {words} {where}]"
        elif tag == "a":
            if self.linked and self.line:
                self.line += " "
            self.links.append((urljoin(self.url, attr.get("href") or ""), len(self.line)))
        elif tag == "q":
            self.line += "“"
        elif tag == "cite" and self.line.strip():
            self.line += "\n— "

    def handle_startendtag(self, tag: str, attrs) -> None:
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag == "main":
            self.flush()
            self.main = False
        if tag in VOID or tag not in self.stack:
            return
        while self.stack:
            top = self.stack.pop()
            self.leave(top)
            if top == tag:
                break

    def leave(self, tag: str) -> None:
        if self.skipping:
            self.skipping -= 1
            return
        if tag in HEADINGS or tag == "summary":
            self.flush()
            self.heading = 0
        elif tag == "strong" and self.stack[-1:] == ["summary"]:
            self.flush()
            self.heading, self.line = 0, self.above
            self.flush()
        elif tag in BLOCKS:
            self.flush()
        if tag == "details":
            self.folds -= 1
        elif tag == "blockquote":
            self.quotes -= 1
        elif tag in ("ol", "ul"):
            self.lists.pop()
            self.marker = ""
            if not self.lists:
                self.blocks.append("\n")
        elif tag == "li":
            self.marker = ""
        elif tag == "q":
            self.line += "”"
        elif tag == "a":
            href, start = self.links.pop()
            words = self.line[start:].strip()
            if href.split("#")[0] == self.url.split("#")[0]:
                # “Back to top ↑” leads nowhere in a file.
                if "↑" in words or "↓" in words:
                    self.line = self.line[:start]
            elif href.startswith("http") and words and href not in words and not self.heading:
                self.line = self.line.rstrip() + f" ({href})"
            self.linked = True

    def handle_data(self, data: str) -> None:
        if self.skipping or not self.main:
            return
        if self.stack and self.stack[-1] == "pre":
            self.line += data
            return
        self.linked = False
        text = SPACE.sub(" ", data)
        if text.startswith(" ") and (not self.line or self.line[-1] in " \n"):
            text = text[1:]
        self.line += text

    def text(self) -> str:
        self.flush()
        out = re.sub(r"[ \xa0]*\xa0[ \xa0]*", " ", "".join(self.blocks))
        return re.sub(r"\n{3,}", "\n\n", out).strip() + "\n"


def to_text(html: str, url: str, picture=lambda address: "") -> str:
    page = Page(url, picture)
    page.feed(html)
    page.close()
    return page.text()


class Lines(HTMLParser):
    """The paragraphs of a page exactly as they were typed, one after another."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.groups: list[list[str]] = []
        self.main = self.inside = False

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag == "main":
            self.main = True
        elif tag == "section" and self.main:
            self.groups.append([])
        elif tag == "p" and self.main and self.groups:
            self.groups[-1].append("")
            self.inside = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "p":
            self.inside = False
        elif tag == "main":
            self.main = False

    def handle_data(self, data: str) -> None:
        if self.inside:
            self.groups[-1][-1] += data


def about(html: str) -> str:
    """What a page says it is, for a list of pages."""
    found = re.search(r'<meta name="description" content="([^"]*)"', html) or re.search(r"<title>([^<]*)", html)
    return unescape(found.group(1)).strip() if found else ""


def typed_lines(html: str) -> list[list[str]]:
    page = Lines()
    page.feed(html)
    return [group for group in page.groups if group]
