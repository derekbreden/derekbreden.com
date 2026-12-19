from ink import bg, circle, group, line, path, rect, text, INK, PAPER, GOLD

NAVY = "#112c45"


def draw(side, changed):
    if side:
        s = bg("#ae9884")
        for x in range(0, 320, 32):
            s += line(x, 0, x, 240, "#958371", 1)
        s += rect(32, 15, 256, 70, "#776959", 10)
        s += rect(32, 11, 256, 70, "#e7dec6", 10)
        s += rect(46, 19, 228, 54, "#342f28", 20)
        for i in range(3):
            x, active = 91+69*i, i == 1+changed
            s += circle(x, 46, 22, GOLD if active else "#4e483e")
            s += text(x, 57, i+1, 32, INK if active else "#aea794", 700, "middle")
        s += rect(19, 95, 282, 145, "#51473d") + rect(22, 97, 276, 143, "#e6deca")
        s += rect(37, 111, 246, 129, "#797566") + rect(41, 116, 238, 124, "#c2bfad")
        s += path("M41 207 L128 116 H158 L41 238 Z M171 240 L279 128 V153 L197 240 Z", "#dbd9c9")
        s += line(160, 117, 160, 240, "#4e493f", 4)
        return s + line(285, 109, 285, 240, "#fbf4e1")
    s = bg(PAPER) + text(20, 40, "Galleries", 26, NAVY, 700)
    s += rect(169, 59, 136, 165, NAVY, 9)
    for i, name in enumerate(("Space", "Fossils", "Lobby")):
        active = i == 1-changed
        y = 91+i*55
        if active:
            s += rect(10, y-32, 149, 49, "#ffcf57", 9) + rect(10, y-29, 6, 43, "#b74f2b", 3)
        s += text(25, y, 3-i, 22, NAVY, 700)
        s += text(52, y, name, 21, NAVY, 700 if active else 400)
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
