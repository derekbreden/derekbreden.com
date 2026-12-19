from prop_art import *


def key(colors):
    _, _, bright, light = colors
    out = path("M-17 -10H46V17H35V6H27V17H16V6H-17Z", bright, EDGE, 4)
    out += line(-10, -4, 38, -4, light, 4)
    out += circle(-23, 0, 24, bright, EDGE, 4)
    out += path("M-39 0Q-37 -16 -22 -17", stroke=light, sw=5)
    return out + circle(-23, 0, 10, "#416078", EDGE, 4)


def chest(colors):
    _, mid, bright, light = colors
    out = rect(-94, 0, 188, 113, "#aa6243", 12, EDGE, 5)
    out += rect(-89, 14, 178, 19, "#d38d57")
    out += rect(-89, 93, 178, 16, "#784535", 4)
    for x in (-80, 62):
        out += rect(x, 0, 18, 113, "#ffce6f", 4, EDGE, 4)
        for y in (20, 96):
            out += circle(x+9, y, 3, EDGE)
    out += line(-93, 49, 93, 49, EDGE, 6)
    out += rect(-35, 23, 70, 65, mid, 12, EDGE, 5)
    out += rect(-32, 26, 64, 52, bright, 10)
    out += path("M-24 46V36H-10", stroke=light, sw=5)
    out += circle(0, 48, 11, EDGE)
    return out + path("M0 44L-8 69H8Z", EDGE)


def draw(side, changed):
    if side:
        out = bg("#25364b") + oval(160, 215, 115, 13, "#172337")
        for x, colors in [(81, ORANGE), (239, BERRY)]:
            out += rect(x-66, 11, 132, 70, "#416078", 16)
            out += place(key(colors), x, 46, 1.12)
        return out + place(chest(ORANGE if changed else BERRY), 160, 99)
    out = bg("#cae8db") + rect(0, 127, 320, 113, "#fff2d2")
    out += rect(0, 127, 320, 7, "#70a994")
    for x, colors in [(58, ORANGE), (262, BERRY)]:
        out += oval(x, 165, 46, 8, "#dab586")
        out += place(bottle(colors), x, 15)
    out += oval(160, 215, 51, 10, "#dab586")
    return out + place(drink(BERRY if changed else ORANGE), 160, 102, 1.09)
