from ink import *


NAVY = "#192947"
FOAM = "#b1e0db"


def moon(sky):
    return circle(0, 0, 23, "#ffe89d") + circle(10, -7, 20, sky)


def train(ink, window):
    out = path("M-42-20H-9V-3H36V14H-42Z M16-5V-17H28V-5Z", ink)
    out += rect(-46, -24, 40, 6, ink, 2) + rect(13, -21, 18, 6, ink, 2)
    out += rect(-35, -14, 17, 11, window, 2)
    for x in (-28, -4, 23):
        out += circle(x, 15, 10, ink) + circle(x, 15, 4, window)
    return out


def waves(ink):
    out = ""
    for y in (-12, 6, 24):
        out += path(f"M-42 {y}q10-13 21 0t21 0t21 0t21 0", stroke=ink, sw=7)
    return out


def hills(ink, snow):
    out = path("M-46 20L-20-15 4 20Z M-22 20L9-26 44 20Z", ink)
    return out + path("M-6-4L9-26 24-5 12-8 7-2 2-7Z", snow)


def lighthouse(ink, light):
    out = path("M-15 25L-10-9H10L15 25Z M-13-18L0-29 13-18Z", ink)
    out += rect(-10, -18, 20, 12, ink)
    out += rect(-6, -16, 12, 8, light)
    out += path("M-12 4H12L13 12H-13Z", light)
    return out + path("M-15-6H15M-25 25H25", stroke=ink, sw=5)


def selector(side, changed):
    out = rect(15, 12, 156, 63, "#fffaf0" if side else "#455676", 9)
    if side:
        out += path("M30 32L47 21 64 32Z M30 61H64", INK, INK, 4)
        for x in [34, 47, 60]:
            out += line(x, 38, x, 55, INK, 5)
        motif = lighthouse(RUST, PAPER) if changed else hills(TEAL, PAPER)
    else:
        out += path("M26 28H41L48 35H66V58H26Z", GOLD)
        out += line(27, 40, 64, 40, "#ab7325", 2)
        motif = waves(FOAM) if changed else train(PAPER, NAVY)
    out += group(motif, "translate(105 43) scale(.75)")
    out += path("M144 39l8 8 8-8", stroke=INK if side else PAPER, sw=3)
    out += rect(182, 12, 123, 63, "#edf4f4", 30)
    out += circle(209, 39, 12, "none", INK, 4) + line(217, 48, 226, 57, INK, 4)
    return out + circle(265, 43, 25, NAVY) + group(moon(NAVY), "translate(265 43) scale(.78)")


def poster(changed):
    sky = "#286585" if changed else "#785080"
    out = rect(15, 88, 290, 139, sky, 5)
    for x, y in [(38, 125), (74, 103), (116, 118), (138, 99), (198, 132), (274, 109)]:
        out += circle(x, y, 2, PAPER)
    out += group(moon(sky), "translate(221 126) scale(1.32)")
    if changed:
        out += path("M15 159Q57 181 121 158T221 168L305 144V227H15Z", NAVY)
        out += group(waves(FOAM), "translate(110 190) scale(1.77 1.05)")
        return out + path("M214 187Q232 174 252 186T290 186", stroke="#52abc9", sw=6)
    out += path("M15 189L72 167 164 185 236 163 305 176V227H15Z", "#472f60")
    out += group(train("#121e38", GOLD), "translate(106 159) scale(1.42)")
    out += rect(15, 194, 290, 8, "#121e38")
    for x in range(28, 300, 39):
        out += rect(x, 202, 9, 25, "#121e38")
    return out


def book(changed):
    cover = "#953c35" if changed else "#286562"
    out = rect(69, 91, 182, 139, "#90846b", 7)
    out += rect(76, 97, 171, 130, PAPER, 5)
    out += rect(69, 86, 182, 136, cover, 6)
    out += line(85, 86, 85, 222, "#00000055", 4)
    out += rect(95, 95, 146, 118, "none", 2, "#ecc887", 1.5)
    out += group(moon(cover), "translate(131 122) scale(.89)")
    if changed:
        out += group(lighthouse(PAPER, cover), "translate(184 149) scale(1.27)")
        out += group(waves(FOAM), "translate(168 196) scale(1.37 .39)")
    else:
        out += group(hills("#152f3f", PAPER), "translate(169 168) scale(1.48 1.35)")
    return out


def draw(side, changed):
    out = bg("#dfdccb" if side else NAVY) + selector(side, changed)
    return out + (book(changed) if side else poster(changed))


def thumbnail():
    return (pair(draw(0, False), draw(0, True)),
            "The moon stays in the search box. Switching folders changes the results from a moonlit railway to a moonlit sea.")
