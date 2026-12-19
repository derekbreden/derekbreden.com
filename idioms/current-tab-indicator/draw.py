from ink import *
from window_art import frame, label


def stall(x, accent):
    stall = rect(-31,-24,62,39,"#ffcc73")
    stall += path("M-30 8v-35M30 8v-35",stroke="#87563d",sw=4)
    stall += path("M-38-21L-26-47H26L38-21Z",accent)
    stall += path("M-22-21l6-26h11l-2 26ZM22-21l-6-26H5l2 26Z",PAPER)
    stall += rect(-34,0,68,13,accent,2)
    for i in range(5):
        stall += circle(-20+i*10,-5,5,"#b53f2b" if i%2 else "#598656")
    return group(stall,f"translate({x} 201)")


def market():
    result = label(160,107,"Night market",27,PAPER,700,SERIF)
    result += label(160,135,"5–10 pm",18,PAPER)
    result += path("M24 102Q50 139 112 148M296 102Q270 139 208 148",stroke="#ad927b",sw=1.5)
    for x,y in [(29,109),(44,123),(62,133),(83,142),(105,147)]:
        for cx in [x,320-x]:
            result += circle(cx,y+2,4,GOLD)
    for x, color in [(72,"#d75535"), (160,"#348375"), (248,"#d75535")]:
        result += stall(x,color)
    return result


def kite_show():
    result = rect(20,78,280,136,"#91c9d5",5)
    result += path("M20 186Q84 159 152 188T300 166V214H20","#52927b")
    result += path("M20 202Q85 175 148 195T300 193V214H20","#225359")
    result += label(160,116,"Kite show",24,INK,700,SERIF)
    result += label(160,143,"2–4 pm",18)
    kite = path("M0 0Q22 15 3 30T2 67",stroke=PAPER,sw=2)
    kite += path("M0 0L-23-45L0-65L23-45Z","#cb4835",PAPER,1.5)
    kite += path("M0 0L-23-45H0V-65L23-45H0Z",GOLD)
    result += group(kite,"translate(52 158) rotate(18)")
    result += group(kite,"translate(255 166) rotate(-26) scale(.82)")
    return result


def draw(side, changed):
    result = bg("#ccdcd9" if side else "#ebd1b2")
    result += frame(13,17,294,206,"#252f47")
    focus = 2 if changed else 1
    selected = focus if side else 1
    for i,day in enumerate(["Fri","Sat","Sun"]):
        x = 22+93*i
        fill = GOLD if side and i==selected else "#e1e9eb"
        result += rect(x,25,90,45,fill,4)
        result += label(x+45,55,day,21)
        if i == focus:
            outline = rect(x+5,30,80,35,"none",3,INK,2)
            result += f'<g stroke-dasharray="3 3">{outline}</g>'
        if not side and i == selected:
            result += rect(x+20,58,50,4,RUST,2)
    return result + (kite_show() if selected==2 else market())
