from ink import *


def draw(side, changed):
    if side:
        out = bg("#f8f2e4") + text(20, 40, "Lane times", 25, INK, 700, font=SERIF)
        out += path("M20 54H300M20 58H300", stroke="#998259", sw=1.3)
        for j, (swimmer, time) in enumerate([("Iris", "11.18"), ("Will", "11.88" if not changed else "18.08"), ("May", "18.11")]):
            y = 97+53*j
            if j == 1:
                out += rect(12, y-33, 296, 44, "#f9dc8c", 4)
            out += text(20, y, swimmer, 26, INK, 400, font=SERIF)
            for k, digit in enumerate(time):
                out += text([200, 224, 242, 260, 284][k], y, digit, 32, INK, 700, "middle")
        return out
    out = bg("#152739")
    out += rect(15, 23, 290, 194, "#0a1824", 12, "#4f6670", 2)
    out += text(34, 62, "LANE  2", 19, "#99b8c2", 700, font=MONO)
    out += text(288, 62, "SEC", 16, "#99b8c2", 700, "end", MONO)
    out += line(33, 76, 287, 76, "#365667", 1)
    for i, d in enumerate("18.08" if changed else "11.88"):
        x = 32+52*i
        out += rect(x, 95, 47, 73, "#203542", 4)
        out += text(x+23.5, 152, d, 58, GOLD, 700, "middle", MONO)
    for x in range(36, 290, 13):
        out += line(x, 185, x, 193, "#4b6b76", 1)
    return out
