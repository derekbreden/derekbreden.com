from ink import *


def draw(side, changed):
    if side:
        out = bg("#1a2d40")
        if not changed:
            out += text(20,39,"DEPARTS",14,PAPER,700) + text(141,39,"TO",14,PAPER,700)
        for i,town in enumerate(["Westport","Linden","Rose Hill"]):
            y = 52+60*i
            out += rect(9,y,302,52,"#263f55")
            out += text(21,y+35,"10:"+str(14+20*i),23,GOLD,700,font=MONO)
            out += text(140,y+35,town,24,PAPER,700)
        return out
    out = bg("#b7bca7") + rect(11,33,298,173,PAPER,8)
    out += rect(11,33,298,39,"#176456",8) + text(29,60,"Valley Rail",20,PAPER,700,font=SERIF)
    if not changed:
        out += text(26,109,"FROM",14,MUTED,700) + text(181,109,"TO",14,MUTED,700)
    out += text(25,143,"Westport",26,INK,700) + text(179,143,"Linden",26,INK,700)
    for i in range(53):
        if i%3 == 0 or i%5 == 2:
            out += rect(27+5*i,164,2+i%3,26,INK)
    return out
