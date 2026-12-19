from catalogue_art import coast
from ink import *


def badge(side):
    out = circle(0, 0, 19, "#ac244d" if side else "#212e39", "white", 2)
    if side:
        return out + path("M0 10L-10 0C-16-9-5-14 0-7C5-14 16-9 10 0Z", "white")
    out += rect(-7, -11, 14, 6, "white") + rect(-12, -4, 24, 11, "white", 2)
    out += rect(-8, 2, 16, 10, "white", 1, INK, 1.5)
    return out + circle(8, -1, 1.6, INK) + path("M-4 5H4M-4 8H2", stroke=INK, sw=1.2)


def draw(side, changed):
    dark = "#212e39"
    out = bg("#fff7f1" if side else dark)
    out += text(12, 41, "My collection" if side else "Proofs", 24, "#582637" if side else PAPER, 700)
    for j, x in enumerate((12, 165)):
        out += group(coast([0, 4][j]), f"translate({x} 59) scale(1.43)")
        if j == (side != changed):
            out += group(badge(side), f"translate({x + 119} 83)")
        out += text(x, 195, ["Regatta", "East Light"][j], 18, "#582637" if side else PAPER, 700)
    return out


def thumbnail():
    def proof(side):
        out = bg("#fff7f1" if side else "#212e39")
        out += group(coast(4 if side else 0), "translate(16 12) scale(2.88)")
        return out + group(badge(side), "translate(256 60) scale(2)")

    return (pair(proof(False), proof(True)),
            "A printer covers the sailboat picture’s upper right corner. A heart marks the same corner of the lighthouse.")
