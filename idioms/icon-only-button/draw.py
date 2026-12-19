from ink import *
from window_art import frame


def poster():
    art = rect(0,0,268,86,"#243052",4)
    art += circle(178,41,34,"#ffdc8d")
    art += path("M0 41l36-15 28 17 30-11L180 75l44-29 44-9v45H0", "#626596")
    art += path("M0 27l53 33 35-8 76 19 46-11 58-31v54H0", "#3d4976")
    for x,y in [(16,19),(80,17),(100,26),(226,24),(132,10),(251,12)]:
        art += circle(x,y,1.5,PAPER)
    art += path("M0 75Q114 57 268 69V86H0","#131e37")
    art += circle(138,55,10,"none",INK,3) + circle(176,55,10,"none",INK,3)
    art += path("M138 55l13-14 6 14h-19M157 55l12-18 7 18M169 37h5",stroke=INK,sw=2.7)
    art += path("M160 21l-13 16 12 7-3 9M154 29l12 9",stroke="#161f32",sw=5.5)
    art += path("M159 23l-13 13-6-12-29-3 23-7Z", "#ed533b")
    return art + circle(163,16,6,"#161f32")


def watchlist(saved):
    out = rect(26, 168, 268, 47, "#e8e1d3", 5)
    out += path("M39 175H61V208L50 200 39 208Z", "#8a5313")
    out += rect(76, 175, 102, 33, "#71bfce", 2)
    out += circle(154, 186, 9, "#ffebaa")
    out += path("M76 198L95 180 113 195 133 177 162 201 178 194V208H76Z", TEAL)
    out += path("M124 185L133 177 145 187 136 185 132 188Z", PAPER)
    if saved:
        out += group(poster(), "translate(184 175) scale(.38)")
    else:
        out += '<rect x="185" y="176" width="100" height="31" rx="2" fill="none" stroke="#9c8772" stroke-dasharray="6 5" stroke-width="2"/>'
    return out


def reaction(index, chosen):
    face = INK if chosen else "#7a858c"
    out = circle(0, 0, 22 if chosen else 17, "#ff8958" if chosen else "#dae1e5")
    for x in (-6, 6):
        out += circle(x, -4, 2.3, face)
    y = (9, 8, 6, 4, 3)[index]
    mid = (-2, 3, 6, 10, 14)[index]
    out += path(f"M-8 {y}Q0 {mid} 8 {y}", stroke=face, sw=2.7)
    if chosen:
        out += path("M-11 -11L-3 -8M11 -11L3 -8", stroke=face, sw=2.6)
    return out


def draw(side, changed):
    out = bg("#ecc19f" if not side else "#bbcbd9")
    out += frame(13, 10, 294, 216, PAPER)
    out += group(poster(), "translate(26 20)")
    out += line(26, 162, 294, 162, "#d8d1c6", 1)
    for i in range(5 if side else 1):
        x = 52 + 54 * i if side else 160
        selected = changed and i == 0
        star = path("M0-19L6-6L20-5L10 5L13 19L0 12L-13 19L-10 5L-20-5L-6-6Z",
                    GOLD if selected else "none", "#8a5313", 2.8)
        out += group(star, f"translate({x} 133)")
        if side:
            out += group(reaction(i, selected), f"translate({x} 192)")
    return out if side else out + watchlist(changed)
