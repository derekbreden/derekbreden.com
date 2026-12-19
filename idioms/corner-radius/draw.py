from ink import *


def draw(side, changed):
    key = f"slide-{side}"
    radius = 0 if changed else 50
    out = bg("#15343e" if side else "#b9ab99")
    out += rect(14,12,292,216,"#f8efda" if not side else "#ecedef",radius if side else 7)
    out += f'<clipPath id="{key}">' + rect(35,38,250,164,"white",0 if side else radius) + '</clipPath>'
    out += f'<g clip-path="url(#{key})">'
    out += rect(35,38,250,164,"#eba37b") + circle(98,102,40,"#fce79e")
    out += path("M32 108L162 127 211 86 242 97 288 65V219H32Z","#457478")
    out += path("M31 146L121 157 155 132 232 151 289 115V210H31Z","#183640")
    out += text(279,196,"1986",23,GOLD,700,"end",MONO)
    return out + '</g>'
