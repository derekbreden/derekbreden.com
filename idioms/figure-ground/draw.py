from ink import *


def draw(side, changed):
    if side:
        c="#d9e2d8" if changed else "#18384a"
        out=bg(c)
        for x in range(10,320,30):
            for y in range(15,240,30):
                out+=circle(x,y,3,"#7d988d")
        tool=path("M-119 -48L-80 -16L-48 -36L-85 -70Q-19 -80 -19 -18L91 36A24 24 0 1 1 68 78L-41 19Q-108 40 -119 -48Z","#d9e2d8","#a0acac",2)
        return out+group(tool+circle(80,56,11,c),"translate(160 120) rotate(-52)")
    out=bg("#b7dbe3")+path("M0 49L85 11L158 49L237 8L320 33V240H0Z","#fffaf0")
    for x,y in [(32,51),(75,182),(164,61),(265,45),(292,184),(115,218),(235,195)]:
        out+=path(f"M{x} {y}l15 -4l13 4",stroke="#bfd6de",sw=3)
    c="#fffaf0" if changed else "#965232"
    out+=circle(62,139,18,c,"#d9ddd9",1)
    out+=path("M73 148C45 111 99 83 139 105Q181 127 203 92Q153 65 130 47Q173 43 215 76Q179 24 165 20Q215 17 233 74Q272 77 276 113Q257 132 224 123Q214 142 194 144Q217 156 257 153Q269 163 244 170Q195 175 166 152Q145 153 132 149Q99 169 38 183Q21 175 41 166Z",c,"#c3d1cf",1.6)
    return out+circle(247,95,5,INK)


def thumbnail():
    return pair(draw(0,False),draw(0,True)), "A brown hare and a snow-colored hare have the same outline on the same hillside."
