from ink import *


def draw(side, changed):
    out = bg("#dee7e7" if side else "#b7cead")
    if not side:
        out += rect(148,0,24,240,"#816346")
    for i in range(2):
        y = 33+95*i
        c = "#686568" if changed else ["#b12f42","#087643"][i]
        out += rect(20,y,280,78,"#fafafa" if side else "#f8e7c7",11 if side else 3)
        out += circle(64,y+39,22,c)
        if not side:
            out += path(f"M54 {y+40}l8 8 13-18" if i else f"M55 {y+30}l18 18m0-18-18 18",stroke="white",sw=5)
        out += text(111,y+49,["Court 1","Court 2"][i] if side else ["Birch","Ridge"][i],27,INK,700)
    return out
