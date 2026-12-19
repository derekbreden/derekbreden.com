from ink import *


def draw(side, changed):
    out = bg("#fffbef" if not side else "#fff")
    step = 20 if side else 48
    for i,x in enumerate(range(-8 if not side else 0,320,step)):
        for j,y in enumerate(range(0,240,step)):
            if (i+j)%2 and not changed:
                out += rect(x,y,step,step,"#bdcbd1" if side else "#244948")
            if not side:
                out += rect(x,y,step,step,"none",0,"#97ab97",1)
    if side:
        out += circle(160,120,77,"none","#fff9e8",58)
        out += circle(160,120,77,"none","#d44636",48)
        for a in range(0,360,90):
            out += group(path("M141 21Q160 17 179 21L172 68Q160 66 148 68Z","#fff9e8"),f"rotate({a+45} 160 120)")
    else:
        for x,y in [(64,24),(256,216)]:
            out += circle(x,y,20,"#962e2d")+circle(x,y-3,18,"#ed5937")+circle(x,y-3,12,"none","#ffb16e",2)
        for x,y in [(112,72),(160,120),(208,168)]:
            out += circle(x,y,8,"#ed6534")
    return out
