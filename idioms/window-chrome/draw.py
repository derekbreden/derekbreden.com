from ink import *


def scene():
    out = rect(0,0,280,184,"#b6dddf") + circle(224,55,30,"#ffe195")
    out += path("M0 108L111 61 216 100 280 81V153H0Z","#638782")
    out += rect(0,115,280,69,"#275863")
    out += path("M40 123L132 123 115 139H56Z", "#d25934")
    out += path("M77 114V34L47 114ZM84 114V48L127 114Z",PAPER)
    for y in (149,161,172):
        out += line(y-89,y,y-28,y,"#759c9b",3)
    return out


def draw(side, changed):
    out = bg("#1a242c")
    if changed or side:
        out += group(scene(),"translate(20 28)")
    else:
        out += group(scene(),"translate(74 46) scale(.8)")
        out += rect(0,0,57,240,"#3d4d57")
        out += path("M15 47h27v21H15zM22 42v31M17 130l5-14 17-16 6 6-16 17ZM14 171h29m-15 0v32m-8 0h16",
                    stroke=PAPER,sw=3)
    if side and not changed:
        for i in (0,1):
            x = 63+194*i
            out += circle(x,120,23,"#102029")
            out += path(f"M{x-5 if i else x+5} 109l{10 if i else -10} 11 {-10 if i else 10} 11",stroke=PAPER,sw=4)
    return out
