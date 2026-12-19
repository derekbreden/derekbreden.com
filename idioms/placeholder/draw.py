from ink import *


def draw(side, changed):
    if side:
        out = bg("#27564d")
        out += circle(162,238,104,"#f4e9d2","#a2b5a3",6) + circle(162,238,87,"none","#ba9f57",2)
        out += path("M19 157L49 45H275L307 157Z","#b4996e")
        out += path("M49 45H275L302 167H22Z",PAPER,"#cfbd9e",1)
        out += path("M55 52H268L292 159H32Z","none","#c4a261",1.3)
        out += group(text(162,120,"Guest",36,"#676052",400,"middle",SERIF),"rotate(-5 162 110)")
        out += path("M146 79Q155 80 160 86Q165 80 174 79",stroke="#a69a54",sw=2)
        for x in (28,292):
            out += line(x,179,x,240,"#b7c8c3",8)
            out += line(x,177,x,240,"#e3ebdf",3)
        return out
    out = bg("#e7ebde") + text(21,34,"Cup final",23,INK,700)
    out += path("M117 81H146V179H117M146 130H174",stroke=MUTED,sw=3)
    for i,label in enumerate(["Owls", "Foxes" if changed else "TBD"]):
        y = 56+98*i
        open_spot = i and not changed
        out += rect(15,y,103,50,"#f7f4e6" if open_spot else TEAL,6,TEAL,2)
        out += text(66,y+33,label,22,TEAL if open_spot else "white",700,"middle")
    out += rect(174,105,129,50,GOLD,6)
    return out + text(238,137,"Winner",20,INK,700,"middle")
