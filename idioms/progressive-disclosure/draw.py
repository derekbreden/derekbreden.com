from ink import pair, bg, circle, group, line, path, rect, GOLD, INK, PAPER, TEAL
from catalogue_art import coast
from window_art import cursor


def adjustments():
    s = rect(0, 0, 320, 110, "#293645")
    for y, x in ((28, 222), (79, 124)):
        s += line(76, y, 289, y, "#6d7b8c", 7) + line(76, y, x, y, GOLD, 7)
        s += circle(x, y, 12, PAPER)
    s += circle(38, 28, 8, GOLD)
    for a in range(0, 360, 45):
        s += group(line(38, 14, 38, 10, GOLD, 3), f"rotate({a} 38 28)")
    s += circle(38, 79, 14, "none", PAPER, 3)
    return s + path("M38 65a14 14 0 0 0 0 28z", PAPER)


def locations():
    s = rect(0, 0, 320, 110, "#c5d9bb")
    s += path("M207 0l-28 60-55 50h28l47-46 29-64Z", "#69b8cf")
    s += path("M0 72L283 16H320M38 0l46 110M0 29l320 62M271 0l-61 110", stroke=PAPER, sw=10)
    for x, y in ((92, 8), (237, 40)):
        pin = path("M0 61Q-25 31-25 24a25 25 0 1 1 50 0Q25 31 0 61Z", "#ba3d25", PAPER, 2)
        s += group(pin + circle(0, 23, 9, PAPER), f"translate({x} {y})")
    return f'<svg width="320" height="110">{s}</svg>'


def draw(side, changed):
    expanded = not changed
    if side:
        s = bg("#eae4d6") + rect(17, 19, 136, 92, PAPER, 10)
        s += path("M52 62L85 33 118 62H111V94H59V62Z", INK)
        s += rect(77, 70, 16, 24, PAPER)
        s += rect(167, 19, 136, 92, TEAL if expanded else PAPER, 10)
        color = PAPER if expanded else INK
        for x in (201, 237):
            for y in (37, 66):
                s += rect(x, y, 31, 24, "none", 2, color, 3)
                s += line(x+7, y+11, x+7, y+15, color, 3)
        detail = locations()
    else:
        s = bg("#192734")
        s += group(coast(2), "translate(16 14) scale(1.36)")
        s += rect(174, 34, 130, 62, GOLD if expanded else "#456070", 10)
        color = INK if expanded else PAPER
        for y, x in ((54, 208), (76, 226)):
            s += line(190, y, 244, y, color, 4) + circle(x, y, 6, color)
        s += path("M263 72l11-12 11 12" if expanded else "M263 58l11 12 11-12", stroke=color, sw=4)
        detail = adjustments()
    if expanded:
        s += path("M220 130l15-15 15 15Z", "#c5d9bb" if side else "#293645")
        s += group(detail, "translate(0 130)")
    else:
        s += cursor(273, 84)
    return s


def thumbnail():
    return (pair(draw(0, True), draw(0, False)),
            "Choosing the tiny sliders under the pointer reveals two full-size controls beneath the picture.")
