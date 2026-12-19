from ink import *
from window_art import frame, label


def stall(accent):
    stall = rect(-31,-24,62,39,"#ffcc73")
    stall += path("M-30 8v-35M30 8v-35",stroke="#87563d",sw=4)
    stall += path("M-38-21L-26-47H26L38-21Z",accent)
    stall += path("M-22-21l6-26h11l-2 26ZM22-21l-6-26H5l2 26Z",PAPER)
    stall += rect(-34,0,68,13,accent,2)
    for i in range(5):
        stall += circle(-20+i*10,-5,5,"#b53f2b" if i%2 else "#598656")
    return stall


def kite(icon=False):
    cord = "M0 0Q22 15 0 26" if icon else "M0 0Q22 15 3 30T2 57"
    result = path(cord,stroke=INK if icon else PAPER,sw=4 if icon else 2)
    result += path("M0 0L-23-45L0-65L23-45Z","#cb4835")
    result += path("M0 0L-23-45H0V-65L23-45H0Z","#ffca51")
    return result + path("M0 0L-23-45L0-65L23-45Z",stroke=INK if icon else PAPER,sw=3 if icon else 1.5)


def market():
    result = label(160,117,"Night market",27,PAPER,700,SERIF)
    result += label(160,141,"5–10 pm",18,PAPER)
    result += path("M24 102Q50 139 112 148M296 102Q270 139 208 148",stroke="#ad927b",sw=1.5)
    for x,y in [(29,109),(44,123),(62,133),(83,142),(105,147)]:
        for cx in [x,320-x]:
            result += circle(cx,y+2,4,GOLD)
    for x, color in [(72,"#d75535"), (160,"#348375"), (248,"#d75535")]:
        result += group(stall(color),f"translate({x} 201)")
    return result


def kite_show():
    result = rect(20,91,280,123,"#91c9d5",5)
    result += path("M20 186Q84 159 152 188T300 166V214H20","#52927b")
    result += path("M20 202Q85 175 148 195T300 193V214H20","#225359")
    result += label(160,118,"Kite show",24,INK,700,SERIF)
    result += label(160,143,"2–4 pm",18)
    result += group(kite(),"translate(52 158) rotate(18)")
    result += group(kite(),"translate(255 166) rotate(-26) scale(.82)")
    return result


def draw(side, changed):
    result = bg("#ccdcd9" if side else "#ebd1b2")
    result += frame(12,12,296,211,"#252f47")
    selected = side and changed
    for i,day in enumerate(["Sat","Sun"]):
        x = 20+143*i
        fill = GOLD if side and i==selected else "#e1e9eb"
        result += rect(x,20,137,64,fill,6)
        if i:
            result += group(kite(True),f"translate({x+32} 57) rotate(18) scale(.46)")
        else:
            result += group(stall("#d75535"),f"translate({x+36} 56) scale(.58)")
        result += label(x+92,57,day,25)
        if i == changed:
            outline = rect(x+5,25,127,54,"none",4,INK,4)
            result += f'<g stroke-dasharray="1 8" stroke-linecap="round">{outline}</g>'
        if not side and i == selected:
            result += rect(x+14,68,109,8,RUST,3)
    return result + (kite_show() if selected else market())
