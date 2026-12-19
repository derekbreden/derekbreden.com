from ink import *


def drink(cold, light=False):
    edge = PAPER if light else INK
    if cold:
        cup = path("M2-16L9-31H19", stroke=edge, sw=4)
        cup += path("M-20-15H20L16 26H-16Z", "#a3e5f1", edge, 2)
        cup += path("M-16-5H16L13 23H-13Z", "#d48131")
        cup += path("M-12-8L-3-11 0-1-9 2Z M3-4L12-2 10 8 1 6Z", "#e4f9ff", "#76b6c6", 1)
        return cup + line(-23, -16, 23, -16, edge, 4)
    cup = path("M10-3Q36-7 25 7L14 14", stroke=edge, sw=4)
    cup += path("M-24-6H16Q16 21-4 21Q-24 21-24-6Z", "#ffb965", edge, 2)
    cup += path("M-29 23H21M-12-13Q-7-16-12-20T-12-29M1-13Q6-16 1-20T1-29", stroke=edge, sw=3)
    return cup


def flavor(mint):
    if mint:
        leaf = path("M-3 15Q-30 14-25-11Q-6-12-3 15Z M-2 14Q-9-21 20-23Q27 10-2 14Z", "#72bc71")
        return leaf + path("M-6 22L12-14 M-4 15L-19-4 M2 5L14 0", stroke="#225e40", sw=3)
    lemon = circle(0, 0, 23, "#f5ce42") + circle(0, 0, 18, "#f7c43e", "#fff2bd", 4)
    for a in range(0, 360, 60):
        lemon += group(line(0, 0, 0, 17, "#fff2bd", 2), f"rotate({a})")
    return lemon


def draw(side, changed):
    out = bg("#f2ede3" if side else "#835437")
    if not side:
        out += rect(8, 8, 304, 224, "#223833", 3, "#ac7749", 4)
    for cold, title in enumerate(("Hot", "Iced")):
        x = 86 + 148*cold
        if not changed:
            if side:
                out += rect(x-69, 10, 138, 66, "#d7e2df", 8)
            out += group(drink(cold, not side), f"translate({x-34} 44) scale(.87)")
            out += text(x+21, 52, title, 24, TEAL if side else "#ffda90", 700, "middle", SERIF)
            if not side:
                out += line(x-58, 76, x+58, 76, "#c7ae80", 2)
        for mint in (0, 1):
            y = 115 + 72*mint
            if side:
                out += rect(x-69, y-32, 138, 65, "#fffbf5", 9)
                out += group(drink(cold), f"translate({x-26} {y}) scale(.93)")
                out += group(flavor(mint), f"translate({x-2} {y+9}) scale(.73)")
                out += circle(x+44, y, 13, TEAL)
                out += path(f"M{x+38} {y}h12m-6-6v12", stroke=PAPER, sw=2.5)
            else:
                out += group(flavor(mint), f"translate({x-30} {y})")
                out += text(x+24, y+8, "$" + str(3+cold+mint), 23, PAPER, 400, "middle", SERIF)
    return out
