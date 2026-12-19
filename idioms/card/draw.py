from catalogue_art import coast
from ink import *


def tag(price, birds):
    shape = "M0 0L15-15H78V15H15Z" if birds else "M0-15H78V15H0Z"
    mark = path(shape, "#ffce67" if birds else "#f4a493")
    mark += circle(15 if birds else 10, 0, 3, PAPER)
    return mark + text(48, 7, price, 20, INK, 700, "middle")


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
            card += text(0, 187, title, 22, INK, 700)
            card += group(tag(price, birds), "translate(0 210)")
            out += group(card, f"translate({x} 0)")
        else:
            card = rect(3, 6, 138, 181, "#765335", 2) + rect(0, 0, 138, 181, PAPER, 2)
            card += group(coast(print_id), "translate(8 8) scale(1.22)")
            card += text(69, 130, title, 23, INK, 700, "middle", SERIF)
            card += group(tag(price, birds), "translate(30 154)")
            out += group(card, f"translate({x} 28) rotate({3 if birds else -3} 69 91)")
    return out


def thumbnail():
    return (pair(draw(0, False), draw(1, True)),
            "The birds move from right to left. Their pointed price tag goes with them.")
