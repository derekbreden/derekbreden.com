from ink import *


def tower():
    return (rect(0,0,96,192,"#92d1e1")
            + rect(0,150,96,42,"#508a83") + rect(14,76,68,96,PAPER)
            + path("M5 76L48 10 91 76Z","#cb4425") + rect(38,135,20,37,"#944c32")
            + circle(48,103,21,"#fef5c7",INK,4) + path("M48 89V103L59 111",stroke=INK,sw=4))


def sunset():
    return (rect(0,0,144,96,"#ef9962") + circle(113,29,24,"#fff1a9")
            + path("M0 67L23 53 46 61 67 45 98 66 127 54 144 56V96H0Z",TEAL)
            + path("M0 55L28 66 49 56 91 70 115 59 144 70V96H0Z",INK))


def draw(side, changed):
    out = bg("#dfe9e7" if side else "#596465")
    for center, photo, size in [(84,tower(),(96,192)), (236,sunset(),(144,96))]:
        w,h = size if changed else (144,144)
        x,y = center-w//2,120-h//2
        if not side:
            out += rect(x-3,y-12,w+6,h+24,PAPER,4)
            out += rect(x,y,w,h,"#18232a")
        fit = "slice" if side else "meet"
        out += (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 {size[0]} {size[1]}" '
                f'preserveAspectRatio="xMidYMid {fit}" overflow="hidden">{photo}</svg>')
    return out
