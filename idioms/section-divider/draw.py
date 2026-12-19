from ink import bg, circle, group, line, path, rect, text, PAPER, INK, RUST, MONO


def draw(side, changed):
    boundary = 95 + 45*changed
    if side:
        s = bg("#465359")
        paper = rect(36, 15, 255, 220, "#293237", 2) + rect(32, 11, 255, 220, PAPER, 2)
        paper += path("M98 7 l117 -4 -3 26 -117 6 Z", "#c3bd92")
        paper += text(58, 52, "FRIDAY NIGHT", 17, RUST, 700, font=MONO)
        for i, name in enumerate(("DUST", "BLUE SKY", "HONEY")):
            y = 86+i*45
            paper += text(58, y, i+1, 24, "#79776b", font=MONO)
            paper += text(98, y, name, 26, INK, 700, font=MONO)
        strip = path("M25 0 L296 1 292 5 296 10 292 15 26 14 29 9 24 5 Z", "#f8a630")
        strip += path("M235 7 h42 M50 7 h42", stroke="#874923")
        strip += text(163, 12, "BREAK", 14, "#4e2812", 700, "middle", MONO)
        paper += group(strip, f"translate(0 {boundary-3})")
        paper += line(56, 206, 258, 206, "#c6baa2", 1)
        return s + group(paper, "rotate(-3 160 120)")
    s = bg("#a5c4c5") + rect(11, 11, 298, 220, "#32525a", 8)
    s += rect(16, 16, 288, 208, "#faf1d7", 6)
    s += rect(16, 16, 288, 34, RUST, 5) + rect(90, 19, 140, 28, INK, 14)
    for x in [108, 212]:
        s += circle(x, 33, 10, PAPER) + circle(x, 33, 5, INK)
    s += rect(134, 24, 52, 18, "#c49975", 5)
    for i, name in enumerate(("Dust", "Blue Sky", "Honey")):
        y = 85+i*45
        s += text(88, y, name, 25, INK, 700)
        if i == 0 or i == (1+changed):
            s += rect(32, y-24, 37, 31, INK, 3)
            s += text(50, y-1, "A" if i == 0 else "B", 21, PAPER, 700, "middle")
    s += line(31, boundary+6, 288, boundary+6, RUST, 5)
    for i, color in enumerate(("#f4c05b", "#ea853e", RUST)):
        s += rect(16, 194+8*i, 288, 8, color)
    return s
