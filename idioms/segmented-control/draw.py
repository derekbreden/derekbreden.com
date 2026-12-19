from ink import *


def draw(side, changed):
    if side:
        out = bg("#dbd0b8") + rect(26,22,268,196,"#aaa086",21)
        out += rect(43,39,234,96,"#fff8e4",5)
        out += text(160,78,"Tuesday" if changed else "Monday",25,INK,700,"middle",SERIF)
        out += text(160,116,9 if changed else 8,33,INK,700,"middle")
        out += rect(55,156,210,49,"#5e594c",10) + rect(55,151,210,47,PAPER,10)
        out += line(160,151,160,198,"#625d52",2)
        return out + path("M115 163l-13 12 13 12M204 163l13 12-13 12",stroke=INK,sw=4)
    out = bg("#f4f4ee") + rect(32,21,256,54,"#dcdedb",12)
    out += rect(160 if changed else 35,24,125,48,TEAL,10)
    out += text(97,55,"Day",20,INK if changed else "white",700,"middle")
    out += text(222,55,"Week",20,"white" if changed else INK,700,"middle")
    if changed:
        for i,s in enumerate("MTWTFSS"):
            x = 34+i*42
            out += text(x,130,s,16,MUTED,700,"middle")
            if i == 0:
                out += circle(x,172,19,TEAL)
            out += text(x,179,8+i,20,INK if i else "white",700,"middle")
    else:
        out += text(160,126,"Monday",23,INK,700,"middle") + text(160,198,8,65,TEAL,700,"middle")
    return out
