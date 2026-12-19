from ink import bg, circle, group, line, path, rect, text, GOLD, INK, PAPER

NAVY = "#1f2044"


def logo(moon, x, y):
    if moon:
        mark = path("M0 -15 A15 15 0 1 0 15 3 Q-4 8 0 -15", "#bdb6ff")
        mark += path("M11 -15 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2 Z", PAPER)
    else:
        mark = circle(0, 0, 10, GOLD)
        for a in range(0, 360, 45):
            mark += group(line(0, 14, 0, 17, GOLD, 3), f"rotate({a})")
    return group(mark, f"translate({x} {y})")


def draw(side, changed):
    band = "Moons" if changed else "Suns"
    crew = ("Luz", "Kit") if changed else ("Ira", "Bo")
    accent = "#c8c1ff" if changed else GOLD
    if side:
        s = bg(NAVY)
        for i in range(2):
            y = 38+65*i
            if i == changed:
                s += rect(9, y-26, 52, 52, "#424667", 12, "white", 2)
            s += logo(i, 35, y)
        s += rect(70, 0, 250, 240, "#ebeaf4")
        s += text(87, 34, band, 25, NAVY, 700) + text(87, 60, "Stage plan", 18)
        s += path("M85 78 H305 V181 Q195 237 85 181 Z", NAVY)
        for i, name in enumerate(crew):
            x, y = (144+101*i, 116+24*(i != changed))
            s += circle(x, y, 15, accent) + line(x-7, y, x+7, y, NAVY)
            s += line(x, y-7, x, y+7, NAVY) + text(x, y+38, name, 19, PAPER, 700, "middle")
        s += text(195, 229, "AUDIENCE", 14, NAVY, 700, "middle")
        return s
    s = bg("#f7f4ec") + rect(0, 0, 320, 69, NAVY)
    s += rect(11, 10, 198, 49, "#424263", 9)
    s += logo(changed, 39, 34) + text(68, 43, band, 25, PAPER, 700)
    s += path("M176 30 l7 -7 7 7 M176 39 l7 7 7 -7", stroke=PAPER, sw=3)
    s += text(17, 96, "Rehearsal", 19, NAVY, 700)
    for i, words in enumerate(("When do we start?", "Six." if changed else "Noon.")):
        y = 111+i*41
        s += rect(19, y, 48, 32, accent, 6) + text(43, y+22, crew[i], 17, INK, 700, "middle")
        s += text(78, y+23, words, 19, NAVY)
    return s + rect(16, 197, 288, 33, "white", 6, "#bdb9c5") + text(30, 219, "Message the band", 16, "#686779")
