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


def envelope(opened):
    if opened:
        s = path("M-20-4L0-20 20-4V14H-20Z", "#ad7333")
        s += rect(-15, -15, 30, 25, "white", 2, "#b5a784", 1)
        for y in (-10, -5, 0):
            s += line(-10, y, 10, y, "#49615f", 2)
        s += path("M-20-4L0 6 20-4V14H-20Z", "#df9b4d")
        return s + path("M-20 14L0 2 20 14Z", "#efb664")
    s = rect(-20, -13, 40, 27, "#e39c42", 2)
    s += path("M-20-13L0 4 20-13Z", "#ffcd77")
    return s + path("M-19-11L0 3 19-11", stroke="#9a5a24", sw=2)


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
    s = bg(PAPER) + rect(0, 0, 320, 75, "#e8dcc0")
    s += text(20, 48, "Reading list", 25, INK, 700, font=SERIF)
    s += group(envelope(False), "translate(262 37) scale(1.2)")
    s += circle(289, 24, 17, RED) + text(289, 32, 3-changed, 23, "white", 700, "middle")
    for i, title in enumerate(("A wild garden", "Six kinds of rain", "The last pear")):
        y = 102 + i*54
        opened = changed and i == 0
        if opened:
            s += rect(0, y-27, 320, 54, "#f5ebd8")
        else:
            s += circle(20, y, 6, RED)
        s += group(envelope(opened), f"translate(62 {y})")
        s += line(18, y+27, 302, y+27, "#d8cdb8", 1)
        s += text(99, y+7, title, 20, INK, 400 if opened else 700, font=SERIF)
    return s
