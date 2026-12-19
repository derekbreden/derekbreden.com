from ink import bg, circle, group, line, rect
from catalogue_art import coast


def draw(side, changed):
    out = bg("#28353e" if side else "#e4ece9")
    if changed:
        return out + group(coast(0), "translate(14 10.5) scale(2.92)")
    if side:
        for x, mono in [(9, True), (168, False)]:
            out += group(coast(0, mono), f"translate({x} 66) scale(1.43)")
        out += line(160, 0, 160, 240, "#617485")
        grip = "#e4ece9"
    else:
        out += rect(0, 0, 92, 240, "#20353e")
        out += rect(5, 88, 82, 64, "none", 4, "#ffcb50", 4)
        for i, scene in enumerate((4, 0, 2)):
            out += group(coast(scene), f"translate(10 {17 + 76*i}) scale(.72)")
        out += group(coast(0), "translate(104 43.5) scale(2.04)")
        grip = "#20353e"
    for y in (110, 120, 130):
        out += circle(160 if side else 98, y, 2.5, grip)
    return out
