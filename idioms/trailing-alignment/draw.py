from ink import *


def draw(side, changed):
    out = bg("#f0e4cf" if side else "#203643")
    colors = ["#ed6953", "#e8ad24", "#2ea293", "#7587d1"]
    for i, length in enumerate([147,218,121,181] if changed else [208,143,180,107]):
        y = i * 53 + 40
        color = colors[i]
        if side:
            out += rect(17,y-21,286,42,"#fffdfa",6)
            out += circle(43,y,13,color)
            out += path(f"M72 {y}q14 -13 30 0t30 0",stroke=color,sw=8)
            out += line(132,y,52+length,y,color,8)
            out += circle(52+length,y,8,PAPER,INK,2)
        else:
            out += rect(21,y-20,278,40,"#0e2530",5)
            x = 247-length
            out += rect(x,y-13,length,26,color,2)
            out += rect(x+2,y-12,length-2,6,"#ffffff45")
            out += rect(x+2,y+6,length-2,6,"#00000035")
            out += path(f"M247 {y-13}l39 13-39 13Z","#f4d3a2")
            out += path(f"M272 {y-5}l15 5-15 5Z",color)
            out += line(x+10,y-12,x+10,y+12,PAPER,3)
    return out
