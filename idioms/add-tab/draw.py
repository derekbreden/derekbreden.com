from ink import *
from window_art import frame, label


def draw(side, changed):
    result = bg("#c2d8cf" if not side else "#d7d4b7")
    result += frame(13,15,294,207,"#224946")
    result += rect(18,20,284,150,"#fffdf3",5)
    result += text(31,48,"Loaves sold",21,INK,700)
    for y in [64,93,122,151]:
        result += line(33,y,287,y,"#ccd9cd",1.4)
    for idx,height in enumerate([29,56,70,52,83,63,39]):
        x = 41+36*idx
        if not changed:
            result += rect(x,150-height,20,height,TEAL if idx != 4 else RUST,3)
        else:
            result += rect(x,146,20,4,"#a9b9b2",2)
    active = 2 if changed else 1
    for i,name in enumerate(["Jan","Feb","Mar"][:active+1]):
        x = 21+i*66
        if i == active:
            result += rect(x,164,64,48,"#fffdf3",6)
        else:
            result += rect(x,173,63,39,"#426763",5)
        result += label(x+32,198,name,19,TEAL if i==active else PAPER)
    x = 278 if side else 178+66*changed
    result += circle(x,191,18,GOLD)
    return result + path(f"M{x-9} 191h18m-9-9v18",stroke=INK,sw=3)
