from ink import *


def album():
    out = rect(-64, -64, 128, 128, "#fc887a", 3) + circle(0, -13, 40, "#ffe58c")
    for y, fill in ((-9, "#ba526b"), (8, "#743968"), (24, "#42285a"), (40, "#281b47")):
        out += path(f"M-64 {y}q26-12 64 0t64 0V64H-64Z", fill)
    return out + path("M-34-26l10 4 8-7M8-15l6 3 7-6", stroke="#4c2353", sw=2.5)


def draw(side, changed):
    if not side:
        out = bg("#211b30")
        colors = rect(-64,-64,128,128,"#fc887a",3) + rect(-64,2,128,62,"#743968",2)
        colors += rect(-64,39,128,25,"#281b47",2)
        out += group(album() if changed else colors, "translate(160 84)")
        out += text(160,179,"Last Light",23,PAPER,700,"middle")
        return out + text(160,207,"Mira Vale",17,"#d4c5eb",400,"middle")
    out = bg("#fcf4ef") + text(23,43,"Last Light",26,INK,700,font=SERIF)
    for i, (name, length) in enumerate([("Southbound",149),("Night fall",112),("Blue hour",128)]):
        y = 99+i*54
        out += line(22,y-34,296,y-34,"#d6c6be",1)
        out += text(28,y,i+1,16,MUTED,700)
        if changed:
            out += text(62,y,name,21,INK,700)
        else:
            out += rect(62,y-16,length,17,"#d9d0ce",5)
    return out
