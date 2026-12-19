from ink import pair, bg, circle, group, line, path, rect, text, INK, PAPER, MONO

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


def train(y, color):
    s = path("M-20 20l8-10m32 10-8-10M-3-15l-4-6H7l-4 6", stroke=PAPER, sw=3)
    s += rect(-19, -17, 38, 32, "#eaf3fc", 7)
    s += rect(-15, -13, 30, 12, "#263653", 3)
    s += rect(-19, 0, 38, 12, COLORS[color], 3)
    for x in (-11, 11):
        s += circle(x, 6, 2.8, PAPER)
    return group(s, f"translate(159 {y})")


def filters(side, filtered):
    s = rect(0, 0, 105, 240, "#344057" if side else "#eee0c8")
    for i, color in enumerate(("All", *COLORS)):
        y = 33+58*i
        if i == filtered:
            s += rect(7, y-24, 91, 48, "#fcf9ed", 7, "#5ed7ce" if side else INK, 3)
            s += path(f"M68 {y}l6 8 13-17", stroke=INK, sw=4)
        for j, name in enumerate(COLORS if i == 0 else [color]):
            if side:
                h = y if i else y-11+11*j
                s += line(23, h, 55, h, COLORS[name], 7)
                s += circle(39, h, 4.5, PAPER, COLORS[name], 3)
            else:
                x = 39 if i else 27+12*j
                s += circle(x, y, 16 if i else 10, COLORS[name], "white", 1.5)
    return s


def draw(side, changed):
    filtered = not changed
    s = bg("#20283a" if side else PAPER) + filters(side, filtered)
    if side:
        trains = [("Red", "8:15"), ("Blue", "8:18"), ("Gold", "8:22"), ("Red", "8:30")]
        shown = [(c, t) for c, t in trains if not filtered or c == "Red"]
        for i, (color, time) in enumerate(shown):
            y = 33+58*i
            s += line(122, y+27, 302, y+27, "#646b79", 1)
            s += train(y, color) + text(292, y+8, time, 26, "#f8c36e", 700, "end", MONO)
        return s
    for y in (79, 152, 225):
        s += rect(119, y-7, 185, 9, "#d0a479", 1) + rect(119, y, 185, 4, "#885b3e")
    colors = ("Red", "Blue", "Gold", "Red", "Blue", "Gold")
    for j, i in enumerate(i for i, c in enumerate(colors) if not filtered or c == "Red"):
        s += cup(163+j%2*88, 49+j//2*73, COLORS[colors[i]], i%2)
    return s


def thumbnail():
    return (pair(draw(0, True), draw(0, False)),
            "Six cups fill the shelves. Select red and only two remain, one striped and one spotted.")
