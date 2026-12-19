from ink import *


def atlas(modern):
    blue = "#15576f" if modern else "#253b70"
    out = rect(-29, -37, 59, 78, "#6e5648", 3)
    out += rect(-28, -37, 57, 76, "#eddfc9", 3)
    out += rect(-30, -41, 59, 77, blue, 3)
    out += circle(3, -7, 18, "#efa754" if modern else "#fbe7af")
    out += path("M-29 0Q-24 -3 -12 1T8 1T29 1V35H-29Z", "#5ab9bf")
    out += path("M-29 9Q-24 7 -12 12T8 12T29 12V36H-29Z", "#2d8895")
    out += path("M-29 23Q-24 26 -12 21T8 21T29 21V36H-29Z", blue)
    if modern:
        out += path("M0 10Q1 -7 -18 -8Q-1 -13 4 -3Q11 -13 23 -9Q8 -5 7 10Z", INK)
    else:
        out += path("M-15 6H20L13 13H-7ZM0 3V-20L-13 3ZM4 3H16L4-13Z", INK)
    out += rect(-29, -41, 6, 77, "#14303d", 2)
    return out + line(-21, -40, -21, 35, GOLD, 1)


def speaker():
    out = rect(26, 22, 53, 76, "#0e0e1c", 7, "#80dbde", 2)
    out += circle(52, 38, 7, "#70ddcc") + circle(52, 69, 19, "#24455a", "#75e2d4", 3)
    out += circle(52, 69, 7, "#89efe3")
    return out + path("M85 48Q95 61 85 74M92 40Q109 61 92 82", stroke="#74ebbd", sw=3.5)


def headphones():
    out = path("M25 186V174A30 30 0 0 1 85 174V186", stroke="#908c9d", sw=8)
    for x in (25, 85):
        out += rect(x-10, 175, 20, 35, "#aca8ba", 7)
    return out


def draw(side, changed):
    if side:
        out = bg("#231f32") + speaker() + headphones()
        out += text(112, 68, "Speaker", 22, PAPER, 700)
        out += path("M259 59l10 11 22-27", stroke="#74ebbd", sw=5)
        out += line(20, 119, 300, 119, "#57505d", 1)
        out += text(112, 176, "Headphones", 20, "#aba7b4")
        out += text(112, 201, "Offline", 16, "#aba7b4")
        if changed:
            out += path("M269 148V161M269 199V212", stroke="#aba7b4", sw=5)
            out += rect(257, 156, 24, 13, "#aba7b4", 3)
            out += rect(257, 194, 24, 11, "#aba7b4", 3)
            out += path("M263 194V188M275 194V188", stroke="#aba7b4", sw=4)
            out += path("M261 173L277 185M261 185L277 173", stroke="#ff937a", sw=4)
        return out
    out = bg("#ebeee8")
    for i, year in enumerate((1996, 2019)):
        y = i*110 + 14
        active = changed and i == 1
        out += rect(13, y, 294, 101, "#fffefa", 8, TEAL if active else "#c4cec5", 3 if active else 1)
        out += group(atlas(i), f"translate(64 {y+50})")
        out += text(110, y+43, "Ocean atlas", 23, INK, 700, font=SERIF)
        out += text(110, y+71, f"{year} edition", 17, "#656b6b")
        if active:
            out += path("M257 173l10 11 22-27", stroke=TEAL, sw=5)
    return out
