from ink import *


def tower():
    return (rect(0,0,120,180,"#b7dfed") + circle(30,39,17,"#ffeeb0")
            + rect(0,143,120,37,"#508a83") + rect(30,66,60,96,PAPER)
            + path("M21 66L60 8 99 66Z",RUST) + rect(51,123,18,39,"#944c32")
            + circle(60,90,18,"#fef5c7",INK,3) + path("M60 79V90L69 96",stroke=INK,sw=3))


def draw(side, changed):
    out = bg("#e7eced" if side else "#303135")
    key = f"tower-{side}"
    if changed:
        out += group(tower(), "translate(24 30)")
    elif side:
        out += f'<clipPath id="{key}">' + rect(12,66,144,108,"white") + '</clipPath>'
        out += f'<g clip-path="url(#{key})">' + group(tower(),"translate(12 12) scale(1.2)") + "</g>"
    else:
        out += rect(12,66,144,108,"#18232a") + group(tower(),"translate(48 66) scale(.6)")
    out += rect(164,66,144,108,"#f0c583") + circle(252,113,28,PAPER)
    out += path("M164 138L192 122 217 130 254 115 274 121 308 97V174H164Z",TEAL)
    out += path("M164 127L199 136 256 127 274 136 308 120V174H164Z",INK)
    return out
