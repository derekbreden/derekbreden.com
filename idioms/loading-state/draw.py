from ink import *


def stamp():
    cut = "#e6dcca"
    out = rect(-41, -48, 82, 96, PAPER)
    for x in range(-36, 37, 9):
        out += circle(x, -48, 2.5, cut) + circle(x, 48, 2.5, cut)
    for y in range(-43, 44, 9):
        out += circle(-41, y, 2.5, cut) + circle(41, y, 2.5, cut)
    out += rect(-34, -41, 68, 82, "#718485")
    out += rect(-30, -37, 60, 74, "none", PAPER, 1.3)
    out += circle(11, -15, 8, PAPER)
    out += path("M-27 17L-11 -10 4 9 12 -1 27 17Z", PAPER)
    return out + line(-24, 26, 24, 26, PAPER, 3)


def draw(side, changed):
    if not side:
        out = bg("#1e443e") + rect(18, 13, 284, 213, "none", "#cca86c", 1.4)
        out += rect(77, 31, 166, 131, "#e6dcca", 3)
        out += group(stamp(), "translate(160 96)")
        return out + text(160, 204, "Penny Red", 27, PAPER, 500, "middle", SERIF)
    out = bg("#f6f1e7")
    out += rect(19, 20, 124, 140, "#e6dcca", 5) + group(stamp(), "translate(81 90)")
    out += text(162, 67, "Penny Red", 24, INK, 700, "start", SERIF)
    out += text(162, 96, "Great Britain", 17, MUTED)
    out += text(162, 122, "1 penny", 17, MUTED)
    out += line(19, 177, 301, 177, "#c9beac", 1.5)
    return out + text(160, 215, "No scan on file" if changed else "Looking for scan…",
                      22, MUTED if changed else TEAL, 700, "middle")
