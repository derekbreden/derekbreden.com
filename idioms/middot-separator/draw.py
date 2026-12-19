from ink import *


def details(items, color, dot):
    widths = {"Pier 4": 61, "8 pm": 52, "Seat 9": 68}
    x = (320 - sum(widths[s] for s in items) - 32 * (len(items) - 1)) / 2
    out = ""
    for j, item in enumerate(items):
        if j:
            out += circle(x + 16, 0, 3.6, dot)
            x += 32
        out += text(x + widths[item] / 2, 8, item, 21, color, 700, "middle")
        x += widths[item]
    return out


def draw(side, changed):
    items = ["Pier 4", "8 pm"] if changed else ["Pier 4", "Seat 9", "8 pm"]
    if side:
        out = bg("#182241") + rect(11, 15, 298, 210, "#2b3658", 14)
        for j, h in enumerate([7, 15, 23, 34, 12, 28, 35, 29, 12, 18, 9, 15, 28, 35, 21, 15, 10, 21, 8]):
            out += rect(36 + j * 13.5, 67 - h, 6, 2*h, "#ffa59a" if j < 9 else "#9fded8", 3)
        out += text(160, 146, "The High Tides", 30, PAPER, 700, "middle")
        return out + group(details(items[-1:] + items[:-1], PAPER, "#ffa59a"), "translate(0 184)")
    out = bg("#af4b35") + rect(12, 31, 296, 186, "#833c2e", 4)
    out += rect(12, 25, 296, 186, "#ffe9c3", 4)
    for x in (12, 308):
        out += circle(x, 119, 11, "#af4b35")
    out += text(160, 60, "★   ADMIT ONE   ★", 16, RUST, 700, "middle")
    out += text(160, 99, "The High Tides", 32, INK, 700, "middle", SERIF)
    out += path("M32 116H288M32 168H288", stroke=RUST, sw=1.3)
    out += group(details(items, INK, RUST), "translate(0 142)")
    for x in range(25, 296, 12):
        out += line(x, 189, x + 4, 189, "#bf8150", 1.5)
    return out
