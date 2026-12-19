from ink import *


def key_tag(code):
    tag = circle(0, -57, 18, "none", "#aa7944", 6) + circle(0, -57, 18, "none", "#ffdb8b", 2)
    tag += path("M-30-59H30L58-14 37 74H-37L-58-14Z", "#62472f")
    tag += path("M-30-64H30L58-19 37 69H-37L-58-19Z", "#ffde91", "#d7a953", 2)
    tag += circle(0, -50, 6, "#644a33", "#daa958", 3)
    tag += path("M-18-58A18 18 0 0 1 18-58Q18-46 0-50", stroke="#795531", sw=5)
    tag += path("M-18-58A18 18 0 0 1 18-58Q18-46 0-50", stroke="#ffdb8b", sw=2)
    tag += text(0, -3, "Cabin", 25, "#583726", 700, "middle", SERIF)
    tag += line(-29, 10, 29, 10, "#96562b", 1)
    if code:
        tag += text(0, 39, code, 20, "#6c4024", 700, "middle", MONO)
    return tag


def draw(side, changed):
    if side:
        out = bg("#f6f5ed") + text(17, 36, "Key register", 24, INK, 700)
        for i, location in enumerate(("Hill", "Lake")):
            y = 48 + i*86
            out += line(16, y, 304, y, "#c8d4d3", 1)
            out += rect(17, y+12, 64, 60, "#d9e8e0", 9)
            out += group(path("M0 20L23 0 46 20H39V40H7V20Z", TEAL) + rect(18, 23, 10, 17, "#d9e8e0"),
                         f"translate(26 {y+22})")
            out += text(97, y+38, "Cabin", 22, INK, 700)
            out += text(303, y+51, location, 20, TEAL, 700, "end")
            if not changed:
                out += text(97, y+63, ["C-17", "C-71"][i], 17, MUTED, 400, font=MONO)
        return out
    out = bg("#5b3831")
    for y in range(0, 240, 16):
        out += path(f"M0 {y}q40 6 120 1t200 0", stroke="#704238", sw=3)
    for i, x in enumerate((83, 237)):
        tag = key_tag("" if changed else ["C-71", "C-17"][i])
        tag += circle(0, -69, 7, "#674b37") + circle(-1, -71, 5, "#cf9a58")
        out += group(tag, f"translate({x} 120) rotate({-6 if i else 5})")
    return out
