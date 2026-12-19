from ink import pair, bg, circle, group, line, path, rect, text, GOLD, INK, PAPER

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


def portrait(i):
    skin = ("#935334", "#f4c398", "#d68956", "#855137")[i]
    hair = ("#392229", "#ba4731", "#27283d", "#111722")[i]
    accent = "#c8c1ff" if i >= 2 else GOLD
    s = circle(0, 0, 26, accent)
    s += rect(-18, -19, 36, 38, hair, 15 if i != 1 else 8)
    s += path("M-18 18Q0-5 18 18Q0 34-18 18Z", NAVY)
    s += circle(0, -1, 14, skin)
    if i == 0:
        for x, y in [(-14,-9),(-11,-16),(-4,-18),(6,-18),(13,-13)]:
            s += circle(x, y, 7, hair)
    if i == 1:
        s += path("M-15-4Q-13-21 11-16L17-4Q8-6 6-12Q-2-4-15-4Z", hair)
    if i == 2:
        s += path("M-18-5Q-17-22 10-22L6-17 15-17Q10-2-18-5", hair)
        s += path("M-19 0v-3a19 19 0 0 1 38 0v3", stroke=PAPER, sw=3)
        for x in (-22, 14):
            s += rect(x, -6, 8, 15, PAPER, 3)
    if i == 3:
        s += path("M-17-4h34M-14-4q6 15 12 0M2-4q6 15 12 0", NAVY, NAVY, 3)
        s += rect(-17, -17, 34, 9, "#ca4668", 3)
    else:
        for x in (-6, 6):
            s += circle(x, -1, 1.8, NAVY)
    return s + path("M-4 6q4 4 8 0", stroke=PAPER, sw=1.8)


def stage(changed):
    s = bg(NAVY)
    for i in range(2):
        y = 38 + 65*i
        if i == changed:
            s += rect(9, y-26, 52, 52, "#424667", 12, "white", 2)
        s += logo(i, 35, y)
    s += rect(70, 0, 250, 240, "#ebeaf4")
    s += path("M83 15H307V175Q195 225 83 175Z", NAVY)
    s += path("M86 18h218v20q-38 36-73 2-33 36-74 0-38 36-71-2Z", "#a83449")
    for i in range(2):
        x, y = 145 + 100*i, 137 if i == changed else 97
        s += group(portrait(2*changed + i), f"translate({x} {y}) scale(1.34)")
    for x in (106, 151, 196, 241, 286):
        s += rect(x-17, 207, 34, 25, "#a4a4be", 6)
    return s


def draw(side, changed):
    if side:
        return stage(changed)
    accent = "#c8c1ff" if changed else GOLD
    s = bg("#f7f4ec") + rect(0, 0, 320, 69, NAVY)
    s += rect(11, 10, 198, 49, "#424263", 9) + logo(changed, 39, 34)
    s += text(68, 43, "Moons" if changed else "Suns", 25, PAPER, 700)
    s += path("M176 30l7-7 7 7M176 39l7 7 7-7", stroke=PAPER, sw=3)
    for i, heights in enumerate([(6, 11, 6, 15, 9, 5, 7, 12, 6), (4, 9, 7, 13, 5)]):
        y = 104 + 60*i
        s += group(portrait(2*changed+i), f"translate(41 {y})")
        s += rect(85, y-23, 65+11*len(heights), 46, accent, 14)
        s += path(f"M92 {y}l-16 14h16Z", accent)
        s += path(f"M103 {y-10}v20l16-10Z", NAVY)
        for j, h in enumerate(reversed(heights) if changed else heights):
            x = 134 + 11*j
            s += line(x, y-h, x, y+h, NAVY, 4)
    s += rect(16, 201, 288, 30, "white", 15, "#bdb9c5", 2)
    return s + path("M276 225v-18m-8 8 8-8 8 8", stroke=NAVY, sw=3)


def thumbnail():
    return (pair(stage(False), stage(True)),
            "The frame moves from the sun to the moon. Two different musicians take the stage.")
