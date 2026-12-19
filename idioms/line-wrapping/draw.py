from ink import *


def compass(north,x,y,color):
    arrow = path("M0-10L9 10 0 5-9 10Z",color)
    return group(arrow, f"translate({x} {y}) rotate({0 if north else 180})")


def draw(side, changed):
    if side:
        out = bg("#f1f5fa") + text(16, 34, "Trailheads", 23, "#1f3760", 700)
        for i, word in enumerate(("North", "South")):
            y = 48 + i*88
            out += rect(12, y, 296, 78, "white", 10, "#ced8df")
            out += group(path("M0 13C-32-20 32-20 0 13Z", "#2b7180") + circle(0, -5, 4, "white"),
                         f"translate(38 {y+37})")
            out += text(68, y+28, "Cedar Landing" if not changed else "Cedar Landing…", 20, INK, 700)
            if not changed:
                out += text(68, y+49, word, 20, INK, 700) + compass(i==0,142,y+41,TEAL)
            out += text(68, y+(68 if not changed else 52), ["2 mi", "4 mi"][i], 16, MUTED)
            out += path(f"M271 {y+34}l6 6-6 6", stroke=TEAL, sw=3)
        return out
    out = bg("#bddde3") + path("M0 97L86 32 129 76 212 8 320 105V240H0Z", "#74a59b")
    out += path("M0 157L90 65 166 130 258 74 320 141V240H0Z", "#386a61")
    out += rect(144, 0, 32, 240, "#846246") + rect(165, 0, 11, 240, "#5d4738")
    for i, word in enumerate(("North", "South")):
        y = 31 + i*93
        panel = path("M0 39L36 0H282V78H36Z", "#593d2f", "#38261f", 2)
        panel += path("M57 39H23L38 24M23 39L38 54", stroke="#f9e9bf", sw=4)
        panel += circle(266, 12, 3, "#b68d5f") + circle(266, 66, 3, "#b68d5f")
        out += group(panel, f"translate(19 {y})" if not i else f"translate(301 {y}) scale(-1 1)")
        center = 175 if not i else 145
        out += text(center, y+(31 if not changed else 47), "Cedar Landing" if not changed else "Cedar Landing…", 21, PAPER, 700, "middle")
        if not changed:
            out += text(center-15, y+59, word, 23, PAPER, 700, "middle")
            out += compass(i==0,center+34,y+51,GOLD)
    return out
