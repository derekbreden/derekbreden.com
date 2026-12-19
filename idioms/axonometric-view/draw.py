from math import sqrt

from ink import *


def draw(side, changed):
    def project(x, y, z):
        if changed:
            return (160 + x * 1.27, 176 - z * 1.27)
        return (160 + .87 * (x - y) * sqrt(3) / 2, 166 + .87 * ((x + y) / 2 - z))

    def face(vertices, fill):
        pts = [project(*p) for p in vertices]
        return path("M" + " ".join(f"{u:.1f},{v:.1f}" for u, v in pts) + "Z", fill, edge, 1.2)

    def board(a, b, c, d, z, h):
        result = face([(a, d, z), (b, d, z), (b, d, h), (a, d, h)], front)
        if not changed:
            result += face([(b, c, z), (b, d, z), (b, d, h), (b, c, h)], end)
            result += face([(a, c, h), (b, c, h), (b, d, h), (a, d, h)], top)
        return result

    if side:
        top, front, end, edge = "#b0efe6", "#55c2b3", "#247780", "#172d38"
        out = bg("#193647")
        for x in range(0, 320, 16):
            for y in range(40, 240, 16):
                out += circle(x+8, y, 1, "#375161")
        out += text(16, 26, "Bench 04", 17, PAPER, 700)
        out += text(304, 26, "Front" if changed else "Iso", 15, "#98dfd6", 400, "end", MONO)
    else:
        top, front, end, edge = "#fffdf3", "#ecdcb7", "#bda67f", "#453527"
        out = bg("#fcf4df") + circle(25, 24, 15, edge)
        out += text(25, 30, "3", 18, PAPER, 700, "middle") + text(49, 31, "Fit seat", 19, edge, 700, font=SERIF)
        out += path("M235 17h68m-68 6h68m-68 6h46", stroke="#c6b18c", sw=2)
    if not changed:
        out += face([(-83, -26, 0), (90, -26, 0), (90, 39, 0), (-83, 39, 0)], "#122a37" if side else "#e1d5b9")
    if side:
        for x, y in [(-83, -29), (-83, 15), (69, -29), (69, 15)]:
            out += board(x, x+14, y, y+14, 0, 68)
    else:
        for x in (-83, 69):
            out += board(x, x+14, -29, 29, 0, 68)
    for y in (-36, -11, 14):
        out += board(-98, 98, y, y+22, 68, 80)
    return out
