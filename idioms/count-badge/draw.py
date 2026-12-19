from ink import bg, circle, group, line, path, rect, text, INK, PAPER, SERIF

RED = "#bf3727"
PINE = "#164f45"


def packet(x, y, hue):
    s = rect(0, 0, 77, 103, "#e9d8ab", 3, PINE)
    s += rect(5, 6, 67, 89, PAPER) + rect(27, 6, 23, 5, PINE, 2)
    s += path("M39 84 Q34 65 42 33 M39 79 Q16 79 17 60 Q31 59 39 79 M39 71 Q39 53 60 52 Q60 67 39 71", PINE, PINE)
    for angle in range(0, 360, 60):
        s += group(circle(39, 22, 9, hue), f"rotate({angle} 39 35)")
    s += circle(39, 35, 7, "#543022")
    return group(s, f"translate({x} {y})")


def draw(side, changed):
    if side:
        s = bg("#e4ead6") + rect(0, 0, 320, 75, PINE)
        s += text(20, 48, "Seed basket", 25, PAPER, 700, font=SERIF)
        s += path("M238 33 h48 l-8 24 h-32 Z M249 31 l12 -16 12 16", stroke=PAPER, sw=3)
        s += path("M255 41 v9 M263 41 v9 M271 41 v9", stroke=PAPER)
        s += circle(289, 24, 17, "#ffd261") + text(289, 32, "3", 23, INK, 700, "middle")
        for i, hue in enumerate(("#e46a50", "#efae29", "#8993eb")):
            x = 21+i*100
            if changed and not i:
                s += rect(x-6, 82, 89, 115, "none", 6, PINE, 3)
            s += packet(x, 88 if changed and not i else 106, hue)
        if changed:
            s += text(18, 225, "Poppy   ·   50 seeds", 18, PINE, 700)
        return s
    s = bg(PAPER) + text(23, 52, "New", 29, INK, 700, font=SERIF)
    s += rect(103, 23, 44, 36, RED, 18)
    s += text(125, 49, 3-changed, 23, "white", 700, "middle")
    for i, title in enumerate(("A wild garden", "Six kinds of rain", "The last pear")):
        y = 75 + i*49 + (19 if i and changed else 0)
        s += line(23, y, 298, y, "#d8cdb8", 1)
        if i or not changed:
            s += circle(35, y+25, 6, RED)
        s += text(57, y+32, title, 21, INK, 700 if i or not changed else 400, font=SERIF)
    if changed:
        s += text(57, 128, "In the old orchard, a fox…", 16, "#5f5a4d", font=SERIF)
    return s
