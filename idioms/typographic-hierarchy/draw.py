from ink import *


def draw(side, changed):
    if side:
        out = bg("#173b42") + rect(26,23,268,194,PAPER,8)
        for x in (26,294):
            out += circle(x,132,12,"#173b42")
        for x in range(43,278,11):
            out += line(x,132,x+5,132,"#857d6e",1.4)
        return (out + text(48,67,"MAE LEE",22 if changed else 18,INK,400 if changed else 700)
                + text(48,105,"May 6  •  8 pm",22 if changed else 17)
                + text(48,186,"Seat F4",22 if changed else 40,INK,400 if changed else 700))
    out = bg("#e7d0a8") + rect(25,9,270,222,"#bc4928")
    for i in range(6):
        out += circle(244,52,90-i*13,"none","#e58d51",5)
    out += text(43,99,"MAE LEE",22 if changed else 45,PAPER,400 if changed else 700)
    out += text(44,158,"May 6  •  8 pm",22 if changed else 24,PAPER)
    return out + text(44,200,"Grand Hall",22 if changed else 17,PAPER)
