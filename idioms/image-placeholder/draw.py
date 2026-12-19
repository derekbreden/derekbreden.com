from ink import *


def portrait():
    dark, skin = "#3f2f3c", "#da8a60"
    out = circle(0, 0, 64, "#ffde90")
    out += path("M-40 1Q-47-52-6-55Q43-58 41 3L46 26Q6 48-44 27Z", dark)
    out += path("M-44 45Q-38 20 0 20Q38 20 44 45A64 64 0 0 1-44 45", "#197277")
    out += rect(-10, 10, 20, 22, skin, 9) + circle(0, -6, 28, skin)
    out += path("M-31-12Q-34-49 6-45Q32-43 33-7L14-24Q-5-11-31-12Z", dark)
    for x in (-12, 12):
        out += circle(x, -3, 2.5, dark)
        out += circle(x, -3, 9, "none", dark, 2)
    return out + line(-3, -3, 3, -3, dark, 2) + path("M-6 10q6 5 12 0", stroke=dark, sw=2)


def album():
    out = rect(-64, -64, 128, 128, "#fc887a", 3) + circle(0, -13, 40, "#ffe58c")
    for y, fill in ((-9, "#ba526b"), (8, "#743968"), (24, "#42285a"), (40, "#281b47")):
        out += path(f"M-64 {y}q26-12 64 0t64 0V64H-64Z", fill)
    return out + path("M-34-26l10 4 8-7M8-15l6 3 7-6", stroke="#4c2353", sw=2.5)


def draw(side, changed):
    if side:
        out = bg("#211b30")
        cover = rect(-64, -64, 128, 128, "#423a53", 3)
        cover += path("M-15 16V-20L20-28V8M-15-10L20-18", stroke="#cdc2dc", sw=6)
        for x, y in ((-23, 16), (12, 8)):
            cover += circle(x, y, 10, "#cdc2dc")
        out += group(album() if changed else cover, "translate(160 84)")
        out += text(160, 179, "Afterglow", 23, PAPER, 700, "middle")
        return out + text(160, 207, "June River", 17, "#d4c5eb", 400, "middle")
    out = bg("#eff5f2")
    placeholder = circle(0, 0, 64, "#d6e3de") + circle(0, -16, 20, "#6a827d")
    placeholder += path("M-39 36C-38-2 38-2 39 36Z", "#6a827d")
    out += group(portrait() if changed else placeholder, "translate(160 84)")
    out += text(160, 179, "June River", 23, INK, 700, "middle")
    return out + text(160, 207, "Songwriter", 17, MUTED, 400, "middle")
