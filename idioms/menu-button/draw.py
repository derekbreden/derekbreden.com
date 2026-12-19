from ink import bg, circle, group, path, rect, INK, PAPER, TEAL
from window_art import frame

SUN = "#ffbe30"


def stamp(i):
    if i == 0:
        return path("M0 14L-13 1C-21-8-9-20 0-9C9-20 21-8 13 1Z", "#ed5d57")
    if i == 1:
        return path("M0-17L5-6 17-5 8 4 10 16 0 10-10 16-8 4-17-5-5-6Z", SUN)
    return circle(0, 0, 14, "#238e97")


def draw(side, changed):
    out = bg("#cadcde" if side else "#eadcc7")
    out += frame(17, 20, 284, 200, PAPER, 8)
    out += rect(29, 32, 262, 176, "#2d4366", 3)
    for x, y, r in ((78, 43, 4), (149, 38, 5), (218, 99, 4), (47, 181, 3), (168, 138, 5), (118, 183, 4)):
        out += circle(x, y, r, PAPER)
    out += group(stamp(1), "translate(101 104) rotate(-10) scale(2.25)")
    out += group(stamp(1), "translate(236 145) rotate(14) scale(1.5)")
    if side:
        out += rect(51, 54, 100, 100, "none", 0, "#8be7df", 2)
        for x in (51, 151):
            for y in (54, 154):
                out += rect(x-5, y-5, 10, 10, PAPER)
    out += frame(178, 9, 120, 53, INK if side else "white")
    if side:
        for x in (202, 218, 234):
            out += circle(x, 35, 5, PAPER)
    else:
        out += group(stamp(1), "translate(217 34) scale(1.08)")
    out += path("M257 30l10 10 10-10", stroke=PAPER if side else INK, sw=4)
    if changed:
        return out
    out += frame(178, 69, 120, 161, "white")
    if side:
        out += rect(219, 82, 27, 25, "none", 4, INK, 3)
        out += rect(230, 92, 27, 25, "white", 4, INK, 3)
        out += path("M224 153a15 15 0 1 1 15 12M213 146l11 8 7-13", stroke=INK, sw=4)
        out += path("M221 189h34m-23-7h12m-19 9 2 24h22l2-24M234 197v10m8-10v10", stroke="#b83530", sw=3)
    else:
        out += rect(184, 126, 108, 46, "#d5ede9", 6)
        out += path("M199 149l7 7 14-17", stroke=TEAL, sw=4)
        for i in range(3):
            out += group(stamp(i), f"translate(250 {99+50*i})")
    return out
