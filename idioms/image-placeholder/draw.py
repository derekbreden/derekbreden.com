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


def missing_artwork():
    out = circle(0, 0, 25, "#f8e7d8", "#211b30", 3)
    out += rect(-13, -11, 26, 22, "none", 3, "#583346", 2.8)
    out += path("M-12 7L-5 -1 1 6 6 0 12 6", stroke="#583346", sw=2.5)
    out += circle(6, -5, 2.5, "#583346")
    return out + line(-14, -14, 14, 14, "#f8e7d8", 7) + line(-14, -14, 14, 14, RUST, 4)


def draw(side, changed):
    if side:
        out = bg("#211b30")
        cover = rect(-78, -78, 156, 156, "#423a53", 6)
        cover += path("M-19 23V-27L28-38V12M-19-14L28-25", stroke="#d4c5eb", sw=8)
        for x, y in ((-29, 23), (18, 12)):
            cover += group(circle(0, 0, 14, "#d4c5eb"), f"translate({x} {y}) rotate(-20) scale(1 .8)")
        out += group(cover, "translate(160 98)")
        out += group(missing_artwork(), "translate(227 160) scale(1.17)")
        out += path("M150 191V223L177 207Z", PAPER)
        return out + path("M123 197V217L106 207ZM197 197V217L214 207Z", "#d4c5eb") + path(
            "M105 197V217M215 197V217", stroke="#d4c5eb", sw=4)
    out = bg("#eff5f2")
    placeholder = circle(0, 0, 64, "#d6e3de") + circle(0, -16, 20, "#6a827d")
    placeholder += path("M-39 36C-38-2 38-2 39 36Z", "#6a827d")
    out += group(portrait() if changed else placeholder, "translate(160 98) scale(1.08)")
    if not changed:
        out += circle(160, 98, 79, "none", "#cbdbd8", 8)
        out += path("M160 19A79 79 0 1 1 97 146", stroke=TEAL, sw=8)
        out += circle(222, 149, 26, TEAL, "#eff5f2", 3)
        out += path("M222 136V155M213 146L222 155 231 146M211 162H233", stroke=PAPER, sw=3.5)
    return out + text(160, 218, "June River", 23, INK, 700, "middle")
