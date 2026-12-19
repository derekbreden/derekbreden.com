from ink import *


def draw(side, changed):
    base, dot, faint, rule = (("#102133","#ffedbe","#98b5c6","#485e75") if side
                              else ("#faf3e3","#192e44","#77766d","#bfbdad"))
    out = bg(base)
    for r in (40,80,120,160):
        out += circle(170,130,r,"none",rule,0.6)
    if changed:
        for i in range(72):
            x, y = (179*i+17)%317, (i*i*19+23*i+29)%190+48
            out += circle(x,y,1+i%3*.3,faint)
    points = [(36,86),(85,93),(119,114),(164,120),(185,172),(248,158),(268,96)]
    out += path("M36 86L85 93 119 114 164 120 185 172 248 158 268 96 164 120",stroke=faint,sw=1.5)
    for (x,y), s in zip(points,(5,6,4,5,5,4,8)):
        out += circle(x,y,s+2,base) + circle(x,y,s,dot)
    return (out + text(18,33,"Big Dipper",24,dot,700,font=SERIF)
            + text(268,74,"Dubhe",15,dot,400,"middle"))
