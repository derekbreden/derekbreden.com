from ink import *


def draw(side, changed):
    out = bg("#16222d" if side else "#b2aa99")
    out += rect(12,18,296,206,"#263442" if side else "#d6cfbd",21)
    out += rect(25,36,270,58,"#122725" if side else "#abb793",7)
    out += text(282,79,"5" if changed else "0",38,"#8becda" if side else "#203a2e",400,"end",MONO)
    for i in range(3):
        down = i == 1 and changed
        x = 30+91*i
        y = 128 if down else 117
        out += rect(x-4,115,86,91,"#182330" if side else "#756d5b",14)
        out += rect(x,122,78,80,"#111820" if side else "#978f7f",13)
        fill = ("#394854" if down else "#556776") if side else ("#d9d3c6" if down else "#faf6e7")
        out += rect(x,y,78,72,fill,12) + line(x+11,y+2,x+67,y+2,"#ffffff66",2)
        out += text(x+39,y+48,4+i,34,PAPER if side else INK,700,"middle")
    return out
