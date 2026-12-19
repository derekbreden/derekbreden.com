from ink import *


def draw(side, changed):
    out = bg("#f3ebdf" if side else "#162e32")
    fg = INK if side else "#b7f6be"
    out += text(23,37,"Parts list" if side else "STOCK",22,fg,700,font=SANS if side else MONO)
    out += line(24,52,294,52,fg,1)
    for i,(code,item) in enumerate([("III","Pin"),("WWW","Wheel"),("LTH","Belt")]):
        y = 99+i*52
        if side:
            x = [48,108,79][i]
            out += text(x,y,code,30,fg,anchor="end")
            out += text(293,y,item,18,MUTED,400,"end")
            font = SANS
        else:
            x = 79
            font = MONO
            out += text(x,y,code,30,fg,anchor="end",font=MONO)
        if not changed:
            out += rect(x-1,y-26,14 if side else 19,34,GOLD,2)
        out += text(x,y,"-",30,fg if changed else INK,font=font)
        out += text(x+(12 if side else 18),y,102+i,30,fg,font=font)
    return out
