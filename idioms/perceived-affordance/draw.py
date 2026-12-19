from ink import *


def draw(side, changed):
    if side:
        out=bg("#24334f")
        for x in [84,236]:
            out+=f'<ellipse cx="{x}" cy="183" rx="65" ry="24" fill="#121b31" stroke="#657c93" stroke-width="3"/>'
            y=113 if changed and x==84 else 183
            out+=group(rect(-58,-39,116,38,"#b55c31",6)+
                       '<ellipse rx="58" ry="19" fill="#b55c31"/><ellipse cy="-37" rx="58" ry="19" fill="#f6ac4e"/>'+
                       rect(-12,-59,24,24,"#925437",4)+circle(0,-77,24,"none","#8b5427",12)+circle(0,-79,24,"none",GOLD,10),
                       f"translate({x} {y})")
    else:
        out=bg("#e8d5bc")+rect(19,46,282,136,"#934b2e",4)
        for x in (32,168):
            y=61
            if x==32 and changed:
                out+=rect(29,58,127,108,"#512a23",6)
                out+=path("M32 64V160L12 217V121Z M152 64L132 121V217L152 160Z","#c9824a")
                out+=path("M32 64H152L132 121H12Z","#6b382e")
                x,y=12,121
            out+=rect(x,y,120,102,"#df864f",4,"#683b30",3)
            out+=rect(x+20,y+38,80,22,"#8d4c2e",6)+rect(x+20,y+33,80,17,GOLD,5)
    return out


def thumbnail():
    return pair(draw(1,False),draw(1,True)), "Two identical rings suggest lifting. Only the left piece comes free."
