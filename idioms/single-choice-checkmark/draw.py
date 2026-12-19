from ink import bg, circle, group, line, path, rect, PAPER, TEAL


def cone(scoops):
    out = path("M-39 26H39L0 113Z", "#dc8d42", "#92482b")
    out += path("M-36 33l61 22M-22 60l36 13M-25 52l57-18M-14 75l34-16M-7 89l19-8", stroke="#a34d28", sw=3)
    for i, hue in enumerate(["#cf6137", "#fdf2cd", "#dd6890"][:scoops]):
        out += circle(0, 10-32*i, 40, hue)
    for x, y in [(-26, 8), (-17, -9), (10, 0), (24, -7), (-7, 15)]:
        h = 10 + y - 32*(scoops-1)
        out += line(x, h, x+5, h+6, "#69372f", 3)
    return out


def planet():
    out = circle(0, 0, 37, "#e79b68")
    out += path("M-34-14q32 19 68 0M-29 20q30 12 58 0", stroke="#ffd99b", sw=6)
    out += path("M-34-5C-118 4 118 29 34-5", stroke=PAPER, sw=7)
    return group(out, "rotate(-25)")


def draw(side, changed):
    out = bg("#22263c" if side else "#f4d7c6")
    out += rect(0, 0, 132, 240, "#414561" if side else "#ecd0b9")
    for i in range(3):
        y = 40 + 80*i
        if i:
            out += line(10, y-40, 122, y-40, "#777992" if side else "#be977c", 1.5)
        center, size = (y, .24+.13*i) if side else (y-16+5*i, .34)
        out += group(planet() if side else cone(i+1), f"translate(46 {center}) scale({size})")
        if i == 2*changed:
            out += path(f"M82 {y}l10 11 22-25", stroke="#f4c85b" if side else TEAL, sw=6)
    if side:
        for x, y in ((198, 61), (245, 35), (159, 179), (290, 194), (295, 65), (222, 201)):
            out += path(f"M{x} {y-6}v12m-5-6h10", stroke="#a9aad3", sw=2)
        return out + group(planet(), f"translate(225 120) scale({1.34 if changed else .55})")
    return out + group(cone(3 if changed else 1), "translate(225 105)")
