from ink import *


def draw(side, changed):
    y = 156 if changed else 86
    if side:
        out = bg("#d4ddc4") + rect(143,0,34,240,"#855538")
        out += rect(34,13,252,214,"#315241",8) + rect(42,21,236,198,"none",5,"#f4eacc",2)
        out += text(160,59,"Pines",29,PAPER,700,"middle",SERIF)
        out += path(f"M122 {y}h76m-16-15 16 15-16 15",stroke=GOLD,sw=7)
        return out + text(160,205,"Mill",29,PAPER,700,"middle",SERIF)
    out = bg("#aabcd0") + rect(32,12,256,216,INK,8)
    out += line(84,48,84,192,"#97aeae",5)
    for py,label in [(48,"Hill"),(192,"Lake")]:
        out += circle(84,py,9,INK,"white",4) + text(111,py+9,label,28,PAPER,700)
    return out + text(111,y+6,"9:10",25,GOLD,400,font=MONO)
