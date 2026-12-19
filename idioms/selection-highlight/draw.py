from ink import bg, circle, group, line, path, rect, text, INK, PAPER, GOLD

NAVY = "#112c45"


def visitor():
    s = circle(0, -19, 7, NAVY)
    s += path("M-6 1V22M6 1V22", stroke=NAVY, sw=7)
    s += path("M-13 5V-4Q-13-9-7-9H7Q13-9 13-4V5", stroke="#ba4024", sw=6)
    return s + rect(-8, -10, 16, 16, "#ba4024", 2)


def elevator(changed):
    s = bg("#b9a58d") + rect(111, 0, 186, 240, "#3e434d")
    for x in (122, 286):
        s += line(x, 0, x, 240, "#918e89", 5)
    for y in (83, 157):
        s += line(0, y, 111, y, "#7c6b5b", 6)
        s += line(297, y, 320, y, "#7c6b5b", 6)
    s += rect(18, 10, 76, 220, "#dfd3bf", 10)
    s += rect(25, 17, 62, 206, "#342f28", 8)
    for i in range(3):
        y = 46 + 74*i
        active = i == 1-changed
        s += circle(56, y, 24, GOLD if active else "#4e483e")
        s += text(56, y+12, 3-i, 34, INK if active else "#aea794", 700, "middle")
    y = 120 - 74*changed
    for x in (191, 204, 217):
        s += line(x, 0, x, y-31, "#e0ded5", 4)
    s += rect(130, y-34, 148, 70, "#887965", 4)
    s += rect(130, y-34, 148, 66, "#e6deca", 4)
    s += rect(140, y-28, 128, 55, "#fff8df")
    s += path(f"M141 {y-28}h23v55h-23ZM244 {y-28}h23v55h-23Z", "#b6caca")
    return s + group(visitor(), f"translate(204 {y+1})")


def draw(side, changed):
    if side:
        return elevator(changed)
    s = bg(PAPER) + rect(173, 11, 138, 218, NAVY, 9)
    for i, name in enumerate(("Space", "Fossils", "Lobby")):
        active = i == 1-changed
        y = 46 + 74*i
        if active:
            s += rect(8, y-34, 156, 68, "#ffcf57", 9) + rect(8, y-30, 6, 60, "#b74f2b", 3)
        s += text(21, y+8, 3-i, 24, NAVY, 700)
        s += text(43, y+7, name, 20, NAVY, 700 if active else 400)
    s += group(visitor(), "translate(141 120)")
    s += text(242, 43, "Galleries", 22, PAPER, 700, "middle")
    if changed:
        s += circle(237, 138, 39, "#ef825a")
        s += path("M189 149 Q160 182 245 148 T280 122", stroke=GOLD, sw=6)
        for x, y, r in [(195,82,3), (205,102,2), (278,186,2), (265,202,3), (282,92,4)]:
            s += circle(x, y, r, PAPER)
    else:
        s += circle(235, 136, 48, "#e2b680")
        for i in range(0, 360, 20):
            s += group(path("M236 90 Q224 96 236 109", stroke="#905435", sw=2.5), f"rotate({i} 235 136)")
        s += path("M239 135 C244 127 227 125 227 138 C228 158 257 149 254 130 C248 99 206 108 206 137 Q207 177 259 168 L274 193", stroke=NAVY, sw=5)
    return s
