from ink import *


def draw(side, changed):
    front, top, end, rim = (("#aa512d","#e89b55","#763323","#492746") if side
                             else ("#268485","#68bdbc","#10616d","#153845"))
    out = bg("#fae6bb" if side else "#dee8e8")
    if changed:
        front_plane, end_plane = "translate(45 51) scale(1.13 1)", "translate(271 51) scale(.2 1)"
    else:
        front_plane, end_plane = "matrix(.87 .22 0 1 26 41)", "matrix(.69 -.46 0 1 200 85)"
        out += path("M26 41L116 3L290 47L200 85Z",top,rim,3)
        if side:
            out += path("M47 46L137 8L151 12L61 50Z M164 76L254 38L268 41L178 80Z",rim)
        else:
            out += path("M126 42V28L185 43V57",stroke=rim,sw=9)
        out += group(rect(0,0,130,133,end,1,rim,3)+line(0,42,130,42,rim,4),end_plane)
    if side:
        panel=rect(0,0,200,133,front,2,rim,4)
        for x in [24,157]:
            panel+=rect(x,0,18,133,rim)
            for y in [14,115]:
                panel+=circle(x+9,y,4,GOLD)
        panel += line(0,42,200,42,rim,6)+rect(80,24,40,48,GOLD,6,rim,3)+circle(100,46,7,rim)+rect(96,46,8,15,rim)
    else:
        panel = rect(0,0,200,133,front,3,rim,4)
        for y in (10,49,88):
            panel += rect(9,y,182,35,"#3baca7",2,rim,2)+rect(63,y+6,74,11,"#d3ece0",3,rim,2)
    out += group(panel,front_plane)
    if changed:
        out += path("M273 102H284V132H273",stroke=rim,sw=9)
    else:
        out += group(circle(24,65,11,rim)+circle(106,65,11,rim)+
                     path("M24 64L39 86H120L106 64",stroke=rim,sw=15)+
                     path("M24 64L39 86H120L106 64",stroke=GOLD,sw=9),end_plane)
    return out
