from ink import *


def view(index):
    if index == 0:
        out = rect(0, 0, 240, 126, "#ffbd72") + circle(152, 49, 32, "#fff1b4")
        out += path("M0 70L24 64 44 28 68 28 85 73 129 68 188 77 240 47V126H0Z", "#dc663a")
        out += path("M0 86Q82 72 145 97L240 81V126H0Z", "#843849")
        return out + path("M66 111V38 M66 78Q43 78 43 63V57 M66 64Q88 64 88 45V39", stroke="#313741", sw=13)
    if index == 1:
        out = rect(0, 0, 240, 126, "#96d9dd") + circle(47, 41, 21, PAPER)
        out += path("M0 70Q34 45 79 61T164 65L240 42V126H0Z", "#4199a7")
        out += rect(0, 74, 240, 52, "#205c84")
        out += path("M133 84V12L171 84Z M125 84H91L125 38Z", PAPER)
        out += path("M79 89H186L173 105H99Z", "#152f55")
        return out + path("M106 113H149M161 115H174M26 92H58", stroke="#61b2c7", sw=3)
    if index == 2:
        out = rect(0, 0, 240, 126, "#4a346b") + circle(68, 36, 27, PAPER)
        out += circle(80, 26, 24, "#4a346b")
        return out + path("M0 83L55 60 169 100 204 69 240 76V126H0Z", "#211b46")
    out = rect(0, 0, 240, 126, "#cfeadd")
    for x, y in [(56, 110), (165, 110), (118, 114)]:
        out += group(path('M-58 0L0-99 58 0Z', "#418570"), f"translate({x} {y})")
    return out + rect(0, 97, 240, 29, "#25634f")


def draw(side, changed):
    if side:
        out = bg("#d2c7ad") + rect(15, 9, 290, 221, "#ada186", 21)
        out += rect(31, 15, 258, 143, INK, 8)
        out += group(view(int(changed)), "translate(40 23)")
        out += rect(55, 169, 210, 51, "#5e594c", 10) + rect(55, 166, 210, 47, PAPER, 10)
        out += line(160, 166, 160, 213, "#625d52", 2)
        return out + path("M115 178l-13 12 13 12M204 178l13 12-13 12", stroke=INK, sw=4)
    out = bg("#f4f4ee") + rect(32, 12, 256, 59, "#dcdedb", 12)
    out += rect(160 if changed else 35, 15, 125, 53, TEAL, 10)
    out += rect(78, 28, 39, 27, "none", 3, INK if changed else PAPER, 4)
    for x in (203, 224):
        for y in (25, 43):
            out += rect(x, y, 17, 14, PAPER if changed else INK, 2)
    if changed:
        for i in range(4):
            x, y = 28 + 135*(i % 2), 87 + 75*(i // 2)
            out += group(view(i), f"translate({x} {y}) scale(.53)")
    else:
        out += group(view(0), "translate(28 87) scale(1.1)")
    return out
