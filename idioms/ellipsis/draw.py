from ink import *


def printer(x, y, color, paper):
    glyph = rect(-12,-19,24,18,paper,1,color,2.5)
    glyph += rect(-20,-9,40,20,color,4) + circle(13,-3,2,paper)
    glyph += rect(-12,4,24,15,paper,1,color,2.5)
    glyph += path("M-7 9H7M-7 14H3",stroke=color)
    return group(glyph,f"translate({x} {y})")


def dots(x, y):
    return "".join(circle(x+i*11,y,3.7,GOLD) for i in range(3))


def draw(side, changed):
    if not side:
        out = bg("#ccdfd8") + rect(25,20,270,204,"#ffffff",12)
        if changed:
            out += printer(64,59,TEAL,PAPER) + text(100,68,"Print",27,INK,700)
            for i in (0,1):
                x, y = 45+9*i, 98+8*i
                out += rect(x,y,31,38,PAPER,2,INK,2) + path(f"M{x+6} {y+10}h19m-19 7h16m-16 7h17",stroke=MUTED)
            out += rect(115,98,157,47,"#ebf1ef",8)
            out += path("M131 121h18m88 0h18m-9 -9v18",stroke=TEAL,sw=4)
            out += text(193,130,"2",24,INK,700,"middle")
            return out + rect(152,159,116,44,TEAL,22) + text(210,188,"Print",20,"white",700,"middle")
        out += path("M49 42H79L85 48V73H49ZM56 42V54H75V42M57 73V61H77V73",stroke=INK,sw=3)
        out += text(100,65,"Save",22) + rect(34,84,252,55,TEAL,7)
        out += printer(66,112,"white",TEAL) + text(100,121,"Print",25,"white",700) + dots(164,119)
        return out + path("M55 164L77 186M55 186L77 164",stroke=INK,sw=3) + text(100,184,"Close",22)
    out = bg("#e8d7c1") + rect(12,34,296,172,"#fff9e9",9)
    out += printer(50,61,INK,PAPER) + text(88,70,"Print queue",23,INK,700)
    out += line(28,92,290,92,"#cebda8",1)
    out += rect(29,109,32,42,PAPER,2,INK,2)
    for y in (120,128,136):
        out += line(35,y,54,y,MUTED,2)
    out += rect(69,106,225 if changed else 161,47,INK,5)
    if changed:
        out += text(80,137,"Field notes, vol. 3",20,PAPER,700)
    else:
        out += text(80,137,"Field notes",20,PAPER,700) + dots(195,135)
        out += text(265,135,"2 pp",16,MUTED,400,"middle")
    return out + text(29,182,"Waiting for paper",16,MUTED)
