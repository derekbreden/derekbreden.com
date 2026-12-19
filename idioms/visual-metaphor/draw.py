from ink import *


def draw(side, changed):
    out = bg("#e1e9e8" if side else "#c1b4a3")
    items = [("Maps", 2, "#edbc60"), ("Letters", 35, "#94c5be")]
    if changed:
        items.reverse()
    if side:
        out += rect(13,22,294,196,"#fdfcf7",10) + text(31,61,"Archive",24,INK,700)
        for i,(label,num,c) in enumerate(items):
            y = 91+64*i
            out += path(f"M29 {y}h21l8 8h27v35H29Z",c,INK,1.5)
            out += line(29,y+14,85,y+14,INK,1.5)
            out += text(101,y+29,label,21,INK,700) + text(284,y+29,num,17,MUTED,400,"end")
        return out
    out += rect(13,31,294,195,"#4d4742",8)
    for i,(label,num,c) in enumerate(reversed(items)):
        y = 16+75*i
        out += path(f"M30 {y+28}h13v-22q0-6 6-6h90l16 28h135V204H30Z",c,"#685338",2)
        out += text(57,y+21,label,18,INK,700)
        out += line(35,y+37,284,y+37,"#917e58",1)
    out += rect(10,165,300,68,"#856049",4) + rect(104,177,112,31,"#dcb668",5)
    return out + rect(114,184,92,18,"#3b352b",3)
