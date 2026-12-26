"""Set each story on one small page. Render the matching cover for the site."""
from datetime import datetime, time, timezone
from io import BytesIO
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as ReportFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

from digest import BASE, NAME, SITE, editions, emphasis, lines

W, H = 5.187 * 72, 7.25 * 72
M = 30
WIDTH = W - 2*M
PAPER, INK, RED, PALE, GOLD = map(HexColor, ("#fff9eb", "#201e1b", "#a52b23", "#cebfa3", "#f8ce37"))


def fonts():
    for face, source, axes in [
        ("Read", "literata", {"wght": 400, "opsz": 12}),
        ("Tilt", "literata-italic", {"opsz": 12}),
        ("Display", "literata", {"wght": 800, "opsz": 48}),
        ("Type", "plex-sans", {"wght": 650}),
    ]:
        font = TTFont(SITE / "fonts" / (source + ".woff2"), recalcTimestamp=False)
        instantiateVariableFont(font, axes, inplace=True)
        # ReportLab deduplicates faces by PostScript name. Keep both optical sizes.
        font["name"].setName("Digest-" + face, 6, 3, 1, 0x409)
        font["name"].setName("Digest-" + face, 6, 1, 0, 0)
        stream = BytesIO()
        font.flavor = None
        font.save(stream)
        stream.seek(0)
        pdfmetrics.registerFont(ReportFont(face, stream))
    pdfmetrics.registerFontFamily("Read", normal="Read", italic="Tilt", bold="Display", boldItalic="Tilt")


def lettering(c, text, y, face="Type", size=9, color=INK, width=WIDTH, align="center"):
    size = min(size, width / pdfmetrics.stringWidth(text, face, 1))
    c.setFont(face, size)
    c.setFillColor(color)
    x = {"left": M, "center": W/2, "right": W-M}[align]
    draw = {"left": c.drawString, "center": c.drawCentredString, "right": c.drawRightString}
    draw[align](x, y, text)


def rule(c, y, width=.55, color=PALE):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(M, y, W-M, y)


def paragraph(text, size, color=INK):
    return Paragraph(emphasis(text, "i"), ParagraphStyle(
        "Text", fontName="Read", textColor=color, fontSize=size, leading=size*1.32,
        splitLongWords=False, spaceBefore=0, spaceAfter=0))


def leaf(c, key, name):
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.bookmarkPage(key)
    c.addOutlineEntry(name, key)


def cover(c, issue):
    leaf(c, "cover", NAME)
    lettering(c, f'NO. {issue["number"]}   /   {issue["title"].upper()}', H-29, align="left")
    lettering(c, issue["stamp"].upper(), H-29, align="right")
    rule(c, H-38, 1, INK)
    lettering(c, "Derek’s", H-109, "Display", 79, RED, W-46)
    lettering(c, "Digest", H-181, "Display", 84, RED, W-46)
    c.drawImage(str(SITE / issue["cover"]), 18, 58, W-36, 250, preserveAspectRatio=True)
    lettering(c, issue["cover_line"], 23, "Tilt", 18)
    c.linkRect("Contents", "contents", (0, 0, W, H), thickness=0)
    c.showPage()


def photos(c, dest, images, y):
    gap = 5
    width = (WIDTH - gap*(len(images)-1)) / len(images)
    height = width*775/581
    if c:
        for i, image in enumerate(images):
            x = M + i*(width+gap)
            c.drawImage(str(dest / image["file"]), x, y-height, width, height, preserveAspectRatio=True)
            c.setFillColor(INK)
            c.setFont("Type", 7.25)
            c.drawCentredString(x+width/2, y-height-10, image["time"] + " p.m.")
    return height+16


def body(c, story, dest, size):
    y = H-99
    old_quote = False
    for kind, line in lines(story):
        quote = kind == "quote"
        if kind == "photos":
            y -= photos(c, dest, line, y-2) + 2
        else:
            indent = 14 if quote else 0
            p = paragraph(line, size, RED if quote else INK)
            _, height = p.wrap(WIDTH-indent, H)
            if c:
                if quote:
                    c.setStrokeColor(GOLD)
                    c.setLineWidth(2.5)
                    c.line(M+2, y+(size*.44+1 if old_quote else -2), M+2, y-height+1)
                p.drawOn(c, M+indent, y-height)
            y -= height
        old_quote = quote
        y -= size*.44
    return y


def article(c, issue, story, dest):
    leaf(c, story["slug"], story["title"])
    lettering(c, NAME, H-29, "Display", 12, RED, align="left")
    lettering(c, issue["stamp"].upper(), H-29, align="right")
    rule(c, H-38)
    lettering(c, story["title"], H-78, "Display", 30, INK, align="left")
    for size in (12.5, 12, 11.75, 11.5, 11.25, 11, 10.75, 10.5):
        if body(None, story, dest, size) > 46:
            break
    else:
        raise ValueError(f'Shorten “{story["title"]}” to leave space on the page')
    end = body(c, story, dest, size)
    print(f'{story["page"]}  {story["title"]}: {len(story["text"].split())} words, {size} pt, {end-37:.1f} pt to rule')
    rule(c, 37)
    lettering(c, "derekbreden.com/digest", 21, align="left")
    c.linkURL(BASE + "/" + story["url"], (M, 11, M+118, 34), relative=0)
    lettering(c, str(story["page"]), 21, "Display", 13, RED, align="right")
    c.linkRect("Contents", "contents", (W-M-35, 11, W-M, 34), thickness=0)
    c.showPage()


def back(c, issue):
    leaf(c, "contents", "Contents")
    lettering(c, NAME, H-58, "Display", 36, RED)
    lettering(c, f'{issue["title"]}   /   {issue["stamp"]}', H-83, size=11)
    rule(c, H-101, 1.5, INK)
    note = paragraph(issue["note"], 12)
    _, height = note.wrap(WIDTH, H)
    note.drawOn(c, M, H-122-height)
    y = H-153-height
    for story in issue["story"]:
        lettering(c, story["title"], y, "Display", 15, width=WIDTH-27, align="left")
        lettering(c, str(story["page"]), y, "Type", 13, RED, align="right")
        c.linkRect(story["title"], story["slug"], (M, y-7, W-M, y+17), thickness=0)
        rule(c, y-9)
        y -= 30
    if y < 71:
        raise ValueError("Contents do not fit on the back cover")
    lettering(c, issue["credit"], 73, size=11)
    lettering(c, "Cover photograph · " + issue["cover_caption"], 55)
    lettering(c, "derekbreden.com/digest", 23, "Display", 12, RED)
    c.linkURL(BASE + "/" + issue["url"], (M, 12, W-M, 38), relative=0)
    c.showPage()


def print_issue(issue):
    dest = SITE / issue["url"]
    dest.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory() as temp:
        pdf = Path(temp) / "digest.pdf"
        midday = datetime.combine(issue["date"], time(12), timezone.utc)
        os.environ["SOURCE_DATE_EPOCH"] = str(int(midday.timestamp()))
        c = Canvas(str(pdf), pagesize=(W, H), invariant=True, pageCompression=1, lang="en",
                   initialFontName="Read")
        c.setCreator(NAME)
        c.setTitle(NAME + " · " + issue["title"])
        c.setAuthor(issue["credit"])
        c.setSubject(issue["note"])
        cover(c, issue)
        for story in issue["story"]:
            article(c, issue, story, dest)
        back(c, issue)
        c.save()
        subprocess.run(["pdftoppm", "-f", "1", "-singlefile", "-scale-to-x", "600", "-scale-to-y", "-1",
                        "-jpeg", "-jpegopt", "quality=93", str(pdf), str(dest / "cover")], check=True)
        (dest / pdf.name).write_bytes(pdf.read_bytes())


if __name__ == "__main__":
    fonts()
    for issue in editions():
        print_issue(issue)
