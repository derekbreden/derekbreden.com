from catalogue_art import coast
from ink import *


def draw(side, changed):
    out = bg("#f7f6ee" if side else "#ac8461")
    if side:
        out += text(13, 31, "Coastal prints", 22, TEAL, 700, font=SERIF)
        out += text(306, 30, "By price" if changed else "By title", 15, MUTED, 400, "end")
        out += line(13, 42, 307, 42, "#c2cfc6", 1)
    else:
        for y in range(16, 240, 24):
            out += path(f"M0 {y}q20 6 90 0t115 3t115-5", stroke="#996f50", sw=1)
    for j, x in enumerate([12, 170]):
        birds = j != changed
        title, price, print_id = ("Terns", "$24", 5) if birds else ("Harbor", "$38", 2)
        if side:
            card = group(coast(print_id), "translate(0 58) scale(1.38)")
            card += text(0, 188, title, 22, INK, 700) + text(0, 214, price, 19, TEAL)
            out += group(card, f"translate({x} 0)")
        else:
            card = rect(3, 6, 138, 181, "#765335", 2) + rect(0, 0, 138, 181, PAPER, 2)
            card += group(coast(print_id), "translate(8 8) scale(1.22)")
            card += text(69, 130, title, 23, INK, 700, "middle", SERIF)
            card += line(49, 140, 89, 140, "#c5ba9f", 1)
            card += text(69, 166, price, 22, RUST, 700, "middle", SERIF)
            out += group(card, f"translate({x} 28) rotate({3 if birds else -3} 69 91)")
    return out
