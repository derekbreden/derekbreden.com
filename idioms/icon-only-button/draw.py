from ink import *
from window_art import cursor, frame, label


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


def draw(side, changed):
    result = bg("#ecc19f" if not side else "#bbcbd9")
    result += frame(13,13,294,208,PAPER)
    result += group(poster(),"translate(26 25)")
    result += text(32,150 if side else 167,"Night Ride",26,INK,700,SERIF)
    if not side:
        result += text(33,196,"8 pm  ·  Theater 2",16,MUTED)
    x, y = (54,186) if side else (252,164)
    star = path("M0-19L6-6L20-5L10 5L13 19L0 12L-13 19L-10 5L-20-5L-6-6Z","none","#8a5313",2.8)
    for i in range(5 if side else 1):
        result += group(star,f"translate({x+53*i} {y})")
    if changed:
        tx,ty = (26,116) if side else (142,94)
        result += rect(tx,ty,142,40,INK,5)
        result += path(f"M{x-8} {ty+38}h16l-8 10Z",INK)
        result += label(tx+71,ty+26,"Give one star" if side else "Save for later",17,PAPER)
        result += cursor(x+1,y+1)
    return result
