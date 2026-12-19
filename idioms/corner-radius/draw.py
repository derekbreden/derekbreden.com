from ink import *


def draw(side, changed):
    key = f"slide-{side}"
    outer = 58 if side and not changed else 0
    aperture = 0 if changed or side else 80
    out = bg("#15343e" if side else "#b9ab99")
    out += rect(14,12,292,216,"#ecedef" if side else "#f8efda",outer)
    out += f'<clipPath id="{key}">' + rect(35,38,250,164,"white",aperture) + '</clipPath>'
    out += f'<g clip-path="url(#{key})">'
    out += rect(35,38,250,164,"#9ddbdc") + circle(109,105,40,"#fff2ae")
    out += path("M35 116L88 132 142 96 202 142 285 134V202H35Z","#50838a")
    out += path("M35 160L100 141 156 171 205 143 233 149 274 123 285 126V202H35Z","#183640")
    out += path("M275 46H211L229 66 211 86H275Z", "#d33c21")
    out += circle(260,60,11,"#fff2ae")
    out += line(275,46,275,124,INK,5) + circle(275,46,5,INK)
    return out + '</g>'
