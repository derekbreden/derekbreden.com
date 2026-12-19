from ink import bg, circle, group, line, path, rect, text, INK, PAPER, MONO

COLORS = {"Red": "#cf4731", "Blue": "#326cad", "Gold": "#e5a02a"}


def cup(x, y, hue, pattern):
    s = path("M17 -14 C42 -18 32 10 13 9", stroke=hue, sw=6)
    s += path("M-24 -19 L-18 14 Q-18 23 0 23 Q18 23 18 14 L24 -19 Z", hue)
    s += path("M-24 -19 C-24 -26 24 -26 24 -19 C24 -12 -24 -12 -24 -19", "#673c24", PAPER, 2)
    if pattern:
        for x1 in [-13, 0, 13]:
            s += circle(x1, 2, 3, PAPER)
    else:
        s += path("M-20 -3 Q0 5 20 -3 M-19 4 Q0 12 19 4", stroke=PAPER, sw=3)
    return group(s, f"translate({x} {y})")


def draw(side, changed):
    dark = "#20283a"
    s = bg(dark if side else PAPER)
    s += rect(0, 0, 104, 240, "#344057" if side else "#eee0c8")
    ink = "white" if side else INK
    s += text(15, 35, "Line" if side else "Glaze", 19, ink, 700)
    for i, label in enumerate(("All", *COLORS)):
        y = 77+43*i
        if i == changed:
            s += rect(7, y-26, 90, 37, "#bceaf3" if side else INK, 6)
        s += text(18, y, label, 20, (INK if side else PAPER) if i == changed else ink, 700 if i == changed else 400)
    if side:
        s += text(120, 35, "Departures", 22, ink, 700)
        trains = [("Red", "Pier", "8:15"), ("Blue", "Hill", "8:18"), ("Gold", "Oak", "8:22"), ("Red", "Pier", "8:30")]
        for i, (color, name, time) in enumerate(t for t in trains if not changed or t[0] == "Red"):
            y = 77 + i * 43
            s += line(120, y-26, 301, y-26, "#646b79", 1)
            s += circle(134, y-7, 14, COLORS[color])
            s += text(134, y-2, color[0], 15, INK if color == "Gold" else ink, 700, "middle")
            s += text(159, y, name, 19, ink, 700) + text(299, y, time, 19, "#f8c36e", 700, "end", MONO)
        return s
    for y in [79, 152, 225]:
        s += rect(119, y-7, 185, 9, "#d0a479", 1) + rect(119, y, 185, 4, "#885b3e")
    colors = ("Red", "Blue", "Gold", "Red", "Blue", "Gold")
    for j, i in enumerate(i for i, c in enumerate(colors) if not changed or c == "Red"):
        s += cup(163+j%2*88, 49+j//2*73, COLORS[colors[i]], i%2)
    return s
