from ink import bg, circle, group, path, rect, text, PAPER, INK

BLUE = "#274dab"


def boat(sail):
    out = path("M-68 28H68Q50 52 34 52H-50Z", "#5065c9", INK, 3)
    out += path("M-4 22V-55L-56 20H-4Z", "#ffb54e", INK, 3)
    out += path("M-73 60Q-61 54-48 59T-23 59M29 60Q41 54 54 59T79 59", stroke=BLUE, sw=3)
    if sail:
        out += path("M7 -51Q42 -23 50 20H7Z", "#f0644a", INK, 3)
    return out


def avatar(second):
    out = circle(0, 0, 25, "#415280" if second else "#ffbe5c")
    hair = "#352339"
    skin = "#e7a368" if second else "#ae5d3f"
    if not second:
        out += path("M-17 14Q-22-20 0-20Q21-20 17 14Z", hair)
    out += path("M-18 17Q0-6 18 17A25 25 0 0 1-18 17Z", "#dc573c" if second else "#16797b")
    out += circle(0, -4, 13, skin)
    out += path("M-14-6Q-16-22 0-19Q15-20 14-6L4-13Q-3-6-14-6Z", hair)
    out += circle(-5, -3, 1.6, hair) + circle(5, -3, 1.6, hair)
    return out + path("M-3 3Q0 6 3 3", stroke=PAPER, sw=1.6)


def draw(side, changed):
    if side:
        out = bg("#282b39") + rect(15, 12, 290, 142, PAPER, 3)
        for x in range(25, 300, 17):
            for y in range(22, 150, 17):
                out += circle(x, y, 1, "#cac2ad")
        out += group(boat(not changed), "translate(148 80)")
        out += path("M244 125L249 104 279 50 293 58 263 112Z", "#ffc552", INK, 2)
        out += path("M244 125L249 104 263 112Z", "#ebc590", INK, 2)
        out += path("M244 125L246 116 251 119Z", INK)
        out += path("M279 50L284 41 298 49 293 58Z", "#e65c52", INK, 2)
        fill, ink, verb = "#fff2b5", INK, "Undo"
    else:
        out = bg("#dae9f4") + group(avatar(False), "translate(41 81)")
        out += rect(79, 11, 157, 97, "white", 16)
        out += path("M85 76Q85 96 66 102H104Z", "white")
        out += group(boat(True), "translate(157 57) scale(.7)")
        if changed:
            out += group(avatar(True), "translate(280 132)")
            out += rect(162, 109, 79, 49, BLUE, 16)
            out += path("M236 134Q236 147 252 154H221Z", BLUE)
            out += path("M201 149C167 124 193 110 201 124C211 110 234 124 201 149Z", "#ffbaa8")
        fill, ink, verb = BLUE, "white", "Reply"
    out += rect(77, 169, 166, 56, fill, 10)
    arrow = path("M-20 0L-4-15V-6Q19-6 20 17Q13 4-4 5V14Z", ink)
    out += group(arrow, "translate(112 196)")
    return out + text(146, 205, verb, 23, ink, 700)
