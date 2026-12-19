from ink import *


def draw(side, changed):
    if side:
        out=bg("#aed7d1")
        out+=rect(62,26,196,196,"#1f52473d",18)
        d="M60 196V39Q60 22 77 22H235Q253 22 253 39V196Q253 213 235 213H77Q60 213 60 196Z" if changed else "M60 196V39Q60 22 77 22H235Q253 22 253 39V143L183 213H77Q60 213 60 196Z"
        out+=path(d,PAPER)
        out+=path("M151 53L168 91L211 95L179 124L189 169L151 146L112 169L122 124L90 95L134 91Z","#ee9034")
        if not changed:
            out+=path("M183 213L172 163Q170 138 200 139L253 143Z","#57757844")
            out+=path("M183 213V162Q183 143 201 143H253Z","#dccab0")
        return out
    out=bg("#20414b")+circle(149,124,103,"#9caeb1")+circle(149,118,103,"#e8e3cf")
    out+=rect(231,92,55,52,"#e8e3cf",11)+circle(149,118,92,"#38777d")+circle(149,118,78,"#b7d9c2")
    out+=circle(149,123,52,"#f1922e")+circle(137,110,5,GOLD)+circle(154,132,6,GOLD)
    out+=path("M150 74Q142 38 110 48Q123 77 150 74",TEAL)
    if not changed:
        out+=path("M215 108H250V98L279 118L250 138V128H215Z","#d54922")
    return out
