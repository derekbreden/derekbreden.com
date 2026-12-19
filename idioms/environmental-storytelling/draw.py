from prop_art import *


def soda(changed):
    out = bg("#8dc9bd")
    for x in range(0, 320, 40):
        out += line(x, 0, x, 137, "#74b9b1", 2)
    for y in (30, 70, 110):
        out += line(0, y, 320, y, "#74b9b1", 2)
    out += rect(0, 127, 320, 113, "#f7ddb4")
    out += oval(87, 182, 60, 9, "#ce9d77") + oval(218, 204, 58, 10, "#ce9d77")
    out += place(bottle(ORANGE, opened=changed), 84, 24, 1.06)
    if changed:
        out += oval(139, 212, 24, 6, "#ce9d77")
        out += place(cap(), 135, 193)
        out += oval(135, 195, 15, 6, CREAM) + oval(135, 195, 11, 4, "#b5824f")
        return out + place(drink(ORANGE), 217, 65, 1.34)
    glass = path("M-33 0H33L26 96Q25 103 0 103Q-25 103 -26 96Z", "#e8fcf1", EDGE, 4)
    glass += path("M-28 7H28L22 93Q0 98 -22 93Z", "#b3e1d6")
    glass += path("M-21 16L-17 76", stroke="#fffdf5", sw=5)
    return out + place(glass, 217, 65, 1.34)


def cookie(bitten=False):
    if bitten:
        shape = "M-2 -36A36 36 0 1 0 36 6Q18 10 19 -5Q2 -3 6 -19Q-6 -22 -2 -36Z"
    else:
        shape = "M0 -36A36 36 0 1 0 0 36A36 36 0 1 0 0 -36Z"
    out = place(path(shape, "#ae5f34", "#683f35", 3), 0, 5)
    out += path(shape, "#f6b24b", "#683f35", 3)
    out += path("M-29 -7Q-26 -19 -14 -24", stroke="#ffdb8a", sw=5)
    chips = [(-11, -14), (-20, 7), (-5, 21), (15, 16), (0, 1)]
    if not bitten:
        chips += [(13, -22), (23, -2)]
    for x, y in chips:
        out += circle(x, y, 4.6, "#683733")
    return out


def paw():
    out = path("M-10 13C-20 9 -6 -4 0 -4S20 9 10 13Q0 10 -10 13", "#583e36")
    for x, y in [(-16, -4), (-6, -14), (6, -14), (16, -4)]:
        out += oval(x, y, 4.7, 6.3, "#583e36")
    return out


def mystery(changed):
    out = bg("#f9efcb")
    for x in range(0, 320, 40):
        out += rect(x, 0, 20, 240, "#f5c8a1")
    for y in range(0, 240, 40):
        out += rect(0, y, 320, 20, "#e1796977")
    out += circle(115, 127, 96, "#b6694b") + circle(111, 120, 96, "#fffeeb", EDGE, 4)
    out += circle(111, 120, 84, "none", "#268e96", 7) + circle(111, 120, 69, "#f7e7c3")
    if changed:
        out += place(cookie(bitten=True), 101, 137, 1.25)
        for x, y, size in [(115, 87, 4), (130, 101, 5), (150, 108, 3), (149, 82, 3), (165, 91, 5)]:
            out += circle(x, y, size, "#a35627")
        for x, y, angle in [(280, 215, -10), (242, 155, -18), (264, 83, -44), (189, 58, -112)]:
            out += place(group(paw(), f"rotate({angle})"), x, y, 1.2)
    else:
        for x, y in [(77, 97), (145, 97), (111, 155)]:
            out += place(cookie(), x, y)
    return out


def draw(side, changed):
    return mystery(changed) if side else soda(changed)
