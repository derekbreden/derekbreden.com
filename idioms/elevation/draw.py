from ink import *


def draw(side, changed):
    if side:
        out = bg("#8fbfc7") + rect(10,11,300,218,"#101820",24)
        out += rect(17,18,286,204,"#283755",18)
        out += line(125,211,195,211,"#9db2c8",4)
        out += text(280,77,"5",48,PAPER,400,"end")
    else:
        out = bg("#b2aa99") + rect(10,21,300,208,"#796c59",21)
        out += rect(10,12,300,208,"#e7ddc8",21)
        out += rect(25,29,270,61,"#726958",7) + rect(25,34,270,56,"#b1bd95",7)
        out += text(280,78,"5",42,"#203a2e",400,"end",MONO)
    for i in range(3):
        down = i == 1 and not changed
        x = 30+91*i
        if side:
            y = 119 if down else 102
            out += rect(x,121,78,70,"#131d34",16)
            out += rect(x,y,78,70,"#395780" if down else "#5878ac",16)
        else:
            y = 129 if down else 107
            out += rect(x-4,109,86,97,"#615849",14)
            out += rect(x,129,78,72,"#ac9a7c",12)
            out += rect(x,y,78,72,"#dacdb8" if down else "#fffaf0",12)
            out += line(x+12,y+4,x+66,y+4,"#ffffffaa",3)
        out += text(x+39,y+48,4+i,36,PAPER if side else INK,700,"middle")
    return out
