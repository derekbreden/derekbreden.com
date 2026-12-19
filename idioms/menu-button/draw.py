from ink import *


def draw(side, changed):
    out = bg("#d3dce5" if side else "#ecdbc3")
    out += rect(44,21,232,54,INK if side else PAPER,9)
    out += text(66,57,"Export" if side else "A4",24,PAPER if side else INK,700)
    out += path("M230 43l10 10 10-10",stroke=PAPER if side else INK,sw=3)
    out += rect(70,96,180,180,PAPER,2)
    for i in range(8):
        out += line(84,120+16*i,218 if i%3 else 166,120+16*i,"#b0b6b7",3)
    if changed:
        out += rect(45,86,234,147,"#00000022",10) + rect(44,80,232,146,"white",10)
        for i,name in enumerate(["PDF","JPEG","Plain text"] if side else ["Letter","A4","A3"]):
            out += text(90,115+45*i,name,20,INK,700 if not side and i==1 else 400)
        if not side:
            out += path("M57 150l7 7 14-18",stroke=TEAL,sw=3)
    return out
