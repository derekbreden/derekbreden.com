from ink import bg, circle, group, line, path, rect, INK, PAPER, GOLD


def draw(side, changed):
    s = bg("#e5edf0" if side else "#594035")
    if not side:
        s += rect(16, 10, 288, 152, "#281e1b", 12)
        s += rect(0, 161, 320, 79, "#b7ab98")
        s += line(0, 162, 320, 162, "#e6dac8", 4)
    for i in range(3 if not side else 1):
        x = 43+i*81 if not side else 124
        s += rect(x-5, 20, 82, 130, "white")
        s += rect(x, 25, 72, 111, "#9cbfd0")
        s += path(f"M{x} 136 v-12 q8 -24 36 -24 t36 24 v12 Z", "#384d85")
        s += circle(x+36, 74, 27, "#a9572b")
        s += path(f"M{x+10} 78 Q{x+3} 31 {x+40} 42 Q{x+68} 42 {x+62} 78 L{x+58} 65 Q{x+31} 66 {x+22} 58 Z", "#392d29")
        for dx in (26, 46):
            s += circle(x+dx, 75, 3, INK)
        if i == 1:
            s += circle(x+36, 89, 5, INK)
        else:
            s += path(f"M{x+29} 87 q7 8 14 0", stroke=PAPER, sw=3)
        if i == 2:
            s += path(f"M{x+7} 69 h58 M{x+13} 70 q12 23 22 0 M{x+38} 70 q12 23 22 0", INK, INK, 4)
    for i in range(2):
        x = (17+i*149) if side else (14+i*106)
        w = 137 if side else (96 if not i else 186)
        accent = i and not changed
        if side:
            s += rect(x, 174, w, 50, "#214c9f" if accent else "none", 8, "#214c9f", 2)
            color = "white" if accent else "#214c9f"
        else:
            s += rect(x, 179, w, 47, "#50483d", 8)
            s += rect(x, 174, w, 45, GOLD if accent else PAPER, 8, INK, 2)
            color = INK
        if i:
            icon = path("M-12-8v-8h24v8M-12 9h-8V-7h40V9h-8M-12 3h24v13h-24z", stroke=color, sw=3)
            icon += circle(13, -2, 1.8, color) + line(-6, 9, 6, 9, color, 2)
        else:
            icon = path("M-20-9h10l4-6h12l4 6h10v23h-40Z", stroke=color, sw=3)
            icon += circle(0, 2, 7, "none", color, 3)
        s += group(icon, f"translate({x+w/2} {199 if side else 196})")
    return s
