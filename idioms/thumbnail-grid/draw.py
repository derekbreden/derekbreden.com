from catalogue_art import coast
from ink import *


def draw(side, changed):
    if side:
        out = bg("#edf4f5") + text(12, 31, "On the coast", 22, INK, 700)
        out += text(307, 30, "Newest first", 14, MUTED, 400, "end")
    else:
        out = bg("#e8dec6") + group(text(13, 30, "ROLL  14", 19, "#564b38", 700, font=MONO), "rotate(-3 13 30)")
        out += text(307, 28, "Contact prints", 16, "#564b38", 400, "end", SERIF)
        for y in (40, 137):
            out += rect(7, y, 306, 93, "#252322", 1)
            for x in range(12, 306, 12):
                out += rect(x, y + 3, 7, 4, "#e8dec6", 1)
    for j in range(6):
        i = 5 - j if side else j
        x = 13 + (j % 3) * 100
        y = (51 if side else 49) + (j // 3) * (79 if side else 97)
        out += group(coast(i, mono=not side), f"translate({x} {y}) scale(.94)")
        if not side:
            out += text(x + 47, y + 82, f"0{i + 1}", 12, PAPER, 700, "middle", MONO)
    if changed:
        if side:
            out += rect(112, 50, 96, 73, "none", 2, "#134ed5", 4)
            out += circle(196, 61, 13, "#134ed5", "white", 2)
            out += path("M190 61l5 5 8-10", stroke="white", sw=3)
        else:
            out += path("M201 148C170 127 90 146 105 191S221 211 214 173Q211 149 175 144",
                        stroke="#f35131", sw=5)
    return out
