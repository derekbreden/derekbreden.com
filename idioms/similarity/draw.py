from ink import *
from grouping_art import bottle


def draw(side, changed):
    out=bg("#f8ecdc" if not side else "#e0ebe7")
    if side:
        out+=path("M0 176Q82 138 151 165T320 128",stroke="#b4dbe2",sw=36)
    for j,c in enumerate(("#cd521c","#673c94")):
        c=INK if changed else c
        y=65+j*112
        if side:
            out+=line(-4,y,324,y,c,13)
            for x in (60,155,255):
                if x==155:
                    out+=rect(x-22,y-22,44,44,PAPER,1,c,9)
                else:
                    out+=circle(x,y,23,PAPER,c,9)
        else:
            out+=rect(20,y+43,280,9,"#c49462",3)
            out+=bottle(106,y,c)+bottle(213,y,c,True)
    return out


def thumbnail():
    return pair(draw(0,False),draw(0,True)), "The packages group into two rows by color or two columns by shape."
