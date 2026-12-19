from ink import *


NAMES = ["First Light", "Low Tide", "The Crossing", "Long Way", "Waves", "Out to Sea"]


def cover(i):
    colors = ["#ff9f7f", "#60c8cd", "#d3b6e8", "#c7df7b", "#eca6ae", GOLD]
    out = rect(0, 0, 44, 44, colors[i], 4)
    if i % 2 == 0:
        out += circle(22, 23, 16, "#422b4f") + circle(22, 23, 6, colors[i])
        out += line(6, 7, 38, 19, "#ffefd1", 3)
    else:
        out += circle(15, 15, 11, "#ffefd1")
        out += path("M0 31Q13 16 26 25T44 15V40H0Z", "#30536c")
        out += path("M8 31Q17 26 22 32T37 27", stroke=colors[i], sw=2)
    return out


def draw(side, changed):
    out = bg("#1f2340" if side else "#fbf8ea")
    count = 24 if side else 6
    first = 3 if changed else 0
    ink = PAPER if side else INK
    out += text(14, 37, "All songs" if side else "Road trip", 25, ink, 700)
    out += text(283, 36, f"{first+1}–{first+3}", 18, "#c2c5ea" if side else MUTED, 400, "end", MONO)
    out += rect(295, 56, 12, 168, "#454967" if side else "#d2e2da", 6)
    h = 168 * 3 // count
    out += rect(295, 56+(h if changed else 0), 12, h, "#d2cdff" if side else TEAL, 6)
    for j in range(3):
        y = 56 + 56*j
        i = j + first
        out += group(cover(i), f"translate(14 {y+6})")
        out += text(72, y+35, NAMES[i], 19, ink, 700)
        if side:
            out += path(f"M255 {y+21}l12 7-12 7Z", "#c2c5ea")
        else:
            out += path(f"M248 {y+24}h17m-17 7h17", stroke=MUTED, sw=2)
    return out
