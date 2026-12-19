from ink import bg, group, line, path, rect, text, INK, PAPER, GOLD, SERIF, TEAL


def chevron(x, y, angle, ink):
    mark = path("M-8 -4 L0 4 8 -4", stroke=ink, sw=3.5)
    return group(mark, f"translate({x} {y}) rotate({angle})")


def draw(side, changed):
    if side:
        s = bg(PAPER) + text(18, 42, "At the museum", 27, TEAL, 700, font=SERIF)
        s += line(18, 59, 302, 59, TEAL, 2)
        s += text(18, 96, "Can I take photos?", 21, INK, 700)
        s += chevron(286, 88, 180 if changed else 0, TEAL)
        if changed:
            s += rect(18, 111, 284, 50, "#d9ebde", 5)
            s += text(31, 143, "Yes, without flash.", 19, INK, font=SERIF)
        y = 179 if changed else 119
        s += line(18, y, 302, y, "#97aea6", 1)
        s += text(18, y+37, "Is there a café?", 21, INK, 700)
        return s + chevron(286, y+29, 0, TEAL)
    s = bg("#213c4b") + text(21, 39, "My files", 24, "white", 700)
    s += rect(0, 55, 320, 44, "#31576a")
    if changed:
        s += path("M32 107 V164 h25 M32 123 h25", stroke="#98bcc7")
    for name, x, y in [("Photos", 58, 87), ("Notes", 58, 212 if changed else 133)]:
        s += chevron(x-26, y-9, 0 if changed and name == "Photos" else -90, "white")
        s += path(f"M{x} {y-21} h14 l6 6 h15 v21 h-35 Z", GOLD)
        s += text(x+48, y, name, 23, "white", 700)
    if changed:
        for i, label in enumerate(("Studio", "Garden")):
            y = 131 + 41*i
            s += path(f"M69 {y-18} h10 l6 5 h12 v17 h-28 Z", "#a4d9d5")
            s += text(110, y, label, 21, "white")
    return s
