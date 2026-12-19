from ink import *


def draw(side, changed):
    if side:
        out=bg("#3a8fa7")
        for x,y in [(17,27),(216,43),(68,194),(245,163),(12,132),(271,209)]:
            out+=line(x,y,x+31,y,"#78cfce",3)
        for x in [-9,213]:
            out+=rect(x,74,116,78,"#644335",2)
            for y in range(77,150,18):
                out+=rect(x,y,116,15,"#d89958")
            for dx in [17,99]:
                for y in (83,141):
                    out+=circle(x+dx,y,8,"#694432")+circle(x+dx,y,5,"#fac36a")
        boat=path("M0 -67Q40 -44 34 52L26 63H-26L-34 52Q-40 -44 0 -67Z","#f7eee2",INK,3)
        boat+=rect(-25,-7,50,51,"#38828b",6)+rect(-21,-22,42,34,RUST,6)+line(-20,15,20,15,PAPER,5)
        return out+group(boat,"translate(160 173) scale(2.1 .9)" if changed else "translate(160 85)")
    out=bg("#ffecbe")
    out+=rect(22,125,276,73,"#186163",12)+rect(22,104,276,71,"#54b8a5",9)
    out+='<ellipse cx="160" cy="137" rx="64" ry="26" fill="#132d36"/>'
    x=160
    r=84 if changed else 45
    y=122 if changed else 152
    out+=rect(x-r,y-62,r*2,62,"#cf4a27")
    out+=f'<ellipse cx="160" cy="{y}" rx="{r}" ry="{r*.34}" fill="#cf4a27"/><ellipse cx="160" cy="{y-62}" rx="{r}" ry="{r*.34}" fill="#fe874c"/>'
    if not changed:
        out+=path("M96 137Q160 189 224 137V174H96Z","#54b8a5")
    return out


def thumbnail():
    return pair(draw(1,False),draw(1,True)), "The narrow boat enters the gap. The wider boat meets the ends of both piers."
