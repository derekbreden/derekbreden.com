from ink import *


def draw(side, changed):
    out = bg("#192f3a" if side else "#eee4cf")
    fg = PAPER if side else INK
    out += text(160,39,"Fern.dst" if side else "Linen 08",24,fg,700,"middle")
    out += rect(26,56,268,158,"#2b4553" if side else PAPER,9)
    if not changed:
        if side:
            out += path("M132 78h37l18 18v40h-55ZM169 78v18h18M145 119l9-9 9 9 10-10",stroke="#c9e4e5",sw=3)
        else:
            out += path("M122 88h20l6-10h24l6 10h20v47h-76Z",stroke=MUTED,sw=3)
            out += circle(160,111,15,"none",MUTED,3)
        out += text(160,169,"No preview for .dst" if side else "No photo attached",19,fg,700,"middle")
        return out+text(160,193,"Open in stitch editor" if side else "Add photo",15,"#90e3cd" if side else TEAL,700,"middle")
    if side:
        out += path("M149 195Q149 126 176 76",stroke="#c8e7ca",sw=3)
        for i in range(5):
            y = 111+18*i
            x = [162,156,153,151,149][i]
            w = 30+i*8
            out += path(f"M{x} {y}q{-w} -3 {-w} -31Q{x-8} {y-26} {x} {y}","#90d6aa")
            out += path(f"M{x} {y}q{w} -1 {w+9} -26Q{x+12} {y-24} {x} {y}","#edd78f")
        return out
    out += path("M65 79H255V198H65Z","#c1774a")
    for x in range(65,256,5):
        out += line(x,75,x,203,"#f6cc96",2)
    for y in range(81,198,6):
        out += line(61,y,259,y,"#d59861",3)
    for y in (105,119,158,172):
        out += line(61,y,259,y,"#854a3e",5)
    return out
