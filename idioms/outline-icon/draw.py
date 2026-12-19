from ink import *


def draw(side, changed):
    if not side:
        out = bg("#eedcc0") + rect(14,12,292,216,PAPER,12)
        out += text(33,53,"On the walk",25,INK,700,font=SERIF)
        for i,name in enumerate(["Linden Café","Old Arch"]):
            y = 87+65*i
            out += text(33,y+25,name,21)
            out += path(f"M237 {y-5}h37v46l-18.5-12-18.5 12Z",TEAL if not i and changed else "none",TEAL,5)
        return out + line(33,137,280,137,"#d6cdbd",1)
    out = bg("#d8e3cd")
    out += path("M-20 200L290-20M20-10L310 256M219-30L336 124M-10 28L256 260",stroke=PAPER,sw=22)
    out += circle(88,88,39,PAPER,TEAL if changed else PAPER,5)
    out += path("M62 73H99V92Q99 105 81 105T62 92Z",INK)
    out += path("M99 77q21 0 14 12-3 6-14 6M62 110h38",stroke=INK,sw=4)
    out += circle(234,162,39,PAPER)
    return out + path("M213 183V143H255V183H245V166A11 11 0 0 0 223 166V183Z",stroke=INK,sw=4)
