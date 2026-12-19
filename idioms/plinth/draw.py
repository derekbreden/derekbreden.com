from ink import *


def draw(side, changed):
    out = bg("#e9dfcd" if side else "#d2e4e2")
    for x,w in ([(24,116),(180,116)] if changed else [(24,272)]):
        out += rect(x,162,w,47,"#293447",8)
        out += rect(x,139,w,51,"#536178",7)
        out += rect(x+4,189,w-8,4,"#dfb363",1)
    for x in [82,238]:
        if side:
            out += group(path("M-26 -94L-6 -130L29 -105L38 -28L9 9L-27 1Z","#9769c1")+
                         path("M-26 -94L-6 -130L7 -87L-23 -52Z","#e7c1f7")+
                         path("M7 -87L29 -105L38 -28L9 9Z","#66429d")+
                         path("M-47 -42L-33 -65L-14 -54L-4 6L-37 2Z","#89cfca")+
                         path("M-14 -54L-4 6L-23 4L-31 -41Z","#438997")+
                         path("M-47 -42L-33 -65L-14 -54L-31 -41Z","#d9fff4"),
                         f"translate({x} 161) scale(1 {1 if x<160 else .77})")
        else:
            out += group(line(0,-120,0,-91,INK,4)+path("M1 -126L45 -114L1 -103Z","#c34229")+
                         path("M-32 -1L-21 -78H24L35 -1Z","#fdf4ce")+
                         path("M15 -75L24 -75L35 -1H19Z","#c6a575")+
                         path("M-35 -69V-99H-22V-85H-7V-99H7V-85H22V-99H35V-69Z","#b66340")+
                         rect(-30,-70,60,7,"#833d2e",2)+rect(-5,-55,10,21,INK,4)+
                         path("M-12 0V-20A12 12 0 0 1 12 -20V0Z",INK)+rect(-39,-5,78,10,"#a05035",2),
                         f"translate({x} 165)")
    return out


def thumbnail():
    return pair(draw(0,False),draw(0,True)), "The same two watchtowers stand first on a common base, then on individual bases."
