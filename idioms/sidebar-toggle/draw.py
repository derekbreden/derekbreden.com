from ink import *
from window_art import cursor, frame, label


def trail():
    terrain = rect(20,66,280,150,"#eedcb4")
    terrain += path("M20 66H215Q183 72 185 93T150 148Q117 160 91 126T20 147Z","#b3cb8e")
    terrain += path("M300 86Q258 71 221 111T242 182T253 216H300", "#71b6bf")
    terrain += path("M20 181Q65 135 108 185T199 175Q232 164 223 216H20", "#c1d496")
    terrain += path("M20 87Q54 93 88 83T129 129T165 104M57 66Q80 77 114 75T166 110Q159 135 176 140M51 199Q79 174 106 198T190 199",stroke="#91ab76",sw=1.6)
    for x,y in [(96,103),(112,115),(162,87),(51,198),(192,200),(176,192),(133,202)]:
        terrain += path(f"M{x} {y-13}l-7 14h14Z", "#457057")
        terrain += line(x,y,x,y+4,"#457057",2)
    route = "M65 151Q80 164 104 158T140 120Q151 107 170 118T187 151Q199 177 221 161L247 142"
    terrain += path(route,stroke=PAPER,sw=9) + path(route,stroke=RUST,sw=4)
    for i,(x,y,name) in enumerate([(65,151,"Mill"),(155,115,"Hill"),(247,142,"Dock")]):
        terrain += circle(x,y,13,RUST,PAPER,2.5) + label(x,y+5,i+1,15,PAPER)
        terrain += rect(x-25,y-43,50,25,PAPER,5) + label(x,y-25,name,16)
    return terrain


def draw(side, changed):
    result = bg("#dec39c" if not side else "#b7cdd2")
    result += frame(14,13,292,209,"#223f46")
    result += label(160,47,"Lake loop",21,PAPER)
    x = 236 if side else 24
    result += rect(x,18,60,42,"#44656d" if changed else GOLD,7)
    color = PAPER if changed else INK
    result += rect(x+10,25,40,28,"none",3,color,3)
    result += rect(x+(36 if side else 10),26,14,26,color,1.5)
    result += trail()
    if not changed:
        x = 196 if side else 20
        result += rect(x,66,104,150,PAPER)
        result += text(x+10,94,"Stops",18,TEAL,700)
        for i,name in enumerate(["Mill","Hill","Dock"]):
            y = 125+i*33
            result += circle(x+20,y-5,11,RUST) + label(x+20,y,i+1,14,PAPER)
            result += text(x+39,y+1,name,17,INK,700)
    return result


def thumbnail():
    pair = draw(0, False) + cursor(63,43) + group(draw(0, True), "translate(320 0)")
    return pair, ("The upper-left button hides the list and reveals the start of the trail. "
                  "The same button stays above the map.")
