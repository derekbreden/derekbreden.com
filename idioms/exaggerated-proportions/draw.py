from ink import *


def draw(side, changed):
    if side:
        out = bg("#d6ebe5")+path("M0 190Q70 150 145 185Q255 146 320 175V240H0Z","#84b370")
        out += path("M103 216L133 92H187L217 216Z","#fff1cb")
        out += path("M187 92L217 216H185L173 92Z","#d8b487")
        out += path("M104 109L160 44L216 109Z","#a94432")+rect(143,179,34,37,TEAL,11)
        blade = line(160,103,160,6,INK,6)+rect(133,4,27,69,GOLD,2,INK,4)
        for a in range(45,360,90):
            out += group(blade,f"rotate({a} 160 103) translate(160 103) scale({.55 if changed else 1}) translate(-160 -103)")
        return out+circle(160,103,13,INK)+circle(160,103,6,PAPER)
    r=23 if changed else 45
    out = bg("#192c45")+rect(0,194,320,46,"#39475a")
    car = path("M27 141L24 99L61 94L90 48H201L237 95L287 103L296 140Z","#fa8040")
    car += path("M77 93L101 58H145V93Z M155 58H195L221 93H155Z","#275265")
    car += rect(16,127,289,18,INK,6)+rect(257,103,31,15,GOLD,4)
    car += rect(96,103,100,11,PAPER,2)+rect(86,34,116,12,INK,3)
    for x in (111,140,169):
        car += rect(x,26,21,13,GOLD,3)
    out += group(car, f"translate(0 {194-r-137})")
    for x in (74,241):
        y=194-r
        out += circle(x,y,r,"#101922","#4b5961",3)+circle(x,y,r*.59,"#bdd3d2")+circle(x,y,r*.39,"#637989")+circle(x,y,r*.2,GOLD)
    return out


def thumbnail():
    return pair(draw(0,False),draw(0,True)), "The same car with two sizes of tires. The large ones almost reach the windows."
