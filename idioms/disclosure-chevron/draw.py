from ink import bg, circle, group, line, path, rect, text, INK, PAPER, GOLD, TEAL
from catalogue_art import coast


def chevron(x, y, angle, ink):
    mark = path("M-11-5L0 6 11-5", stroke=ink, sw=5)
    return group(mark, f"translate({x} {y}) rotate({angle})")


def camera(x, y):
    icon = path("M-20-9h10l4-6h12l4 6h10v23h-40Z", stroke=INK, sw=3)
    icon += circle(0, 2, 7, "none", INK, 3)
    return group(icon, f"translate({x} {y})")


def draw(side, changed):
    expanded = not changed
    if side:
        out = bg(PAPER)
        out += camera(45, 39) + text(92, 47, "Photos", 24, INK, 700)
        out += chevron(286, 39, 180 if expanded else 0, TEAL)
        if expanded:
            out += rect(18, 74, 284, 87, "#d9ebde", 5)
            out += camera(64, 117)
            out += path("M102 117l10 10 20-24", stroke=TEAL, sw=6)
            out += line(160, 86, 160, 149, "#9ac6af", 2)
            out += path("M226 96h16l-12 17h13l-24 28 5-20h-12Z", INK)
            out += circle(228, 117, 30, "none", "#bf3f25", 5)
            out += line(207, 96, 249, 138, "#bf3f25", 5)
        y = 201 if expanded else 111
        out += line(18, y-33, 302, y-33, "#97aea6", 1)
        out += path(f"M24 {y-12}h35q0 27-17 27t-18-27Z", INK)
        out += path(f"M59 {y-9}q21 0-3 16M23 {y+19}h41", stroke=INK, sw=4)
        return out + text(92, y+8, "Café", 24, INK, 700) + chevron(286, y, 0, TEAL)
    out = bg("#213c4b") + rect(0, 7, 320, 63, "#31576a")
    for name, y in [("Photos", 39), ("Notes", 201 if expanded else 111)]:
        out += chevron(32, y, 0 if expanded and name == "Photos" else -90, "white")
        out += path(f"M67 {y-17}h16l6 6h21v26H67Z", GOLD)
        out += text(132, y+8, name, 24, "white", 700)
    if expanded:
        out += path("M32 76v44h35", stroke="#98bcc7", sw=3)
        for i, scene in enumerate((0, 4, 2)):
            out += group(coast(scene), f"translate({82+78*i} 93) scale(.69)")
    return out
