from ink import pair, bg, circle, group, line, path, rect, text, INK, GOLD, PAPER, TEAL
from window_art import cursor


def painting(changed):
    if changed:
        s = rect(0, 0, 100, 100, "#eee0be")
        s += path("M49 98 Q52 68 38 33 M49 92 Q28 90 16 62 Q41 65 49 92 M50 73 Q50 59 75 45 Q81 64 50 73", TEAL, TEAL, 4)
        for angle in range(0, 360, 45):
            s += group(circle(41, 16, 11, "#bd4338"), f"rotate({angle} 41 33)")
        return s + circle(41, 33, 13, "#502429") + circle(41, 33, 7, GOLD)
    s = rect(0, 0, 100, 100, "#5797b6") + circle(62, 38, 21, GOLD)
    s += path("M0 51 L31 24 70 63 100 42 V100 H0 Z", "#234060")
    s += path("M0 61 Q28 52 61 68 T100 65 V100 H0 Z", "#7dd3c4")
    return s + path("M0 87 Q29 64 57 80 T100 76 V100 H0 Z", TEAL)


def artist(changed):
    hair = "#443039" if changed else "#492a20"
    skin = "#f2b886" if changed else "#bd744b"
    s = circle(0, 0, 37, "#c9beea" if changed else "#ffd180")
    s += path("M-25 26Q0-3 25 26Q0 48-25 26Z", "#ee6540" if changed else "#375baa")
    s += circle(0, -3, 21, hair) + circle(0, 1, 17, skin)
    if changed:
        s += path("M-20-3Q-19-25 3-22T20 3Q11-5 8-12Q-6 0-20-3", hair)
        s += circle(12, -20, 11, hair)
    else:
        s += path("M-20-5Q-23-25 2-24T20-1Q9-5 6-13Q-6-3-20-5", hair)
        for x in (-8, 8):
            s += circle(x, 0, 7, "none", INK, 2)
        s += line(-1, -1, 1, -1)
    for x in (-8, 8):
        s += circle(x, 0, 2, INK)
    return s + path("M-4 8q4 4 8 0", stroke=INK)


def draw(side, changed):
    work = painting(changed)
    if side:
        s = bg("#1f273a") + group(work, "translate(18 15)")
        s += path("M178 34v29l-23-14Z M148 34h6v29h-6Z M269 34v29l23-14Z M293 34h6v29h-6Z", PAPER)
        s += rect(198, 22, 50, 52, "#7dd3c4", 26)
        for x in (212, 227):
            s += rect(x, 36, 7, 24, INK, 2)
        s += line(146, 95, 297, 95, "#7b8ba5", 5) + line(146, 95, 190, 95, "#7dd3c4", 5)
        s += circle(190, 95, 7, PAPER)
    else:
        s = bg("#eddfc3")
        for i in (0, 1):
            x = 41 + 138*i
            s += rect(x-8, 12, 116, 116, TEAL if i == changed else "#ab926d", 4)
            s += rect(x-3, 17, 106, 106, PAPER)
            s += group(painting(i), f"translate({x} 20)")
        s += cursor(116 + 138*changed, 100)
    s += rect(190, 146, 119, 68, TEAL, 16) + path("M295 202l13 17-21-8Z", TEAL)
    for y, words in [(173, "Who made"), (197, "this?")]:
        s += text(249, y, words, 19, PAPER, 700, "middle")
    s += rect(11, 137, 169, 90, "white", 17) + path("M18 212l-9 19 22-8Z", "white")
    s += group(artist(changed), "translate(57 182)")
    return s + group(work, "translate(104 151) scale(.62)")


def thumbnail():
    return (pair(draw(0, False), draw(1, True)),
            "The gallery pairs the selected seascape with one artist. The player pairs the flower on the current track with another.")
