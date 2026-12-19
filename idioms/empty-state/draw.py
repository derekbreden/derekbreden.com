from ink import *


def heart(fill, stroke="none", sw=0):
    return path("M0 17C-4 13-20 3-20-7C-20-19-7-22 0-13C7-22 20-19 20-7C20 3 4 13 0 17Z", fill, stroke, sw)


def tabs(favorites):
    out = rect(61, 13, 198, 58, "#cddbd6", 29)
    out += rect(161 if favorites else 65, 17, 94, 50, TEAL, 25)
    for x in (96, 114):
        for y in (26, 44):
            out += rect(x, y, 14, 14, INK if favorites else PAPER, 2)
    return out + group(heart(PAPER if favorites else INK), "translate(208 42) scale(.88)")


def tray(favorites):
    edge = "#5c7e7b"
    out = path("M79 165L103 110H217L241 165V202Q241 210 233 210H87Q79 210 79 202Z", "#d2dfd7", edge, 5)
    out += path("M79 165H127L137 180H183L193 165H241V203Q241 210 234 210H86Q79 210 79 203Z", PAPER, edge, 5)
    if favorites:
        out += '<g stroke-dasharray="5 5">' + group(heart(PAPER, edge, 2.6), "translate(160 124) scale(1.6)") + "</g>"
    else:
        out += circle(160, 124, 32, TEAL, PAPER, 4)
        out += line(160, 110, 160, 138, PAPER, 6) + line(146, 124, 174, 124, PAPER, 6)
    return out


def scenes():
    out = rect(16, 88, 140, 131, "#f7b379", 6)
    out += circle(59, 128, 25, "#fff6b8")
    out += path("M16 173L45 151 75 164 119 121 156 155V211H16Z", "#a04747")
    out += path("M16 160L62 190 100 169 156 196V213Q156 219 150 219H22Q16 219 16 213Z", "#472f44")
    out += rect(164, 88, 140, 131, "#9edce0", 6)
    out += circle(273, 120, 18, "#f9f2cc")
    out += path("M164 154Q187 137 218 151T265 146L304 133V210H164Z", "#4a919c")
    out += path("M164 161H304V213Q304 219 298 219H170Q164 219 164 213Z", "#226487")
    out += path("M216 172V113L245 172Z M209 172H183L209 136Z", PAPER)
    out += path("M177 177H253L244 189H189Z", "#173852")
    return out + path("M192 197H238M208 204H225M263 178H283", stroke="#75bdc4", sw=3)


def draw(side, changed):
    favorites = side and not changed
    out = bg("#fcf1e5" if side else "#e2eeea") + tabs(favorites)
    return out + (scenes() if side and changed else tray(favorites))
