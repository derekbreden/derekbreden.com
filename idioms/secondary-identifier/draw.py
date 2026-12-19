from ink import *


def emblem(lake):
    if lake:
        out = path("M-23 -22L-8 -16Q0 -22 8 -16L23 -22 20 5 0 22 -20 5Z", "#b94321")
        out += path("M-20 -4Q-8 -4 0 10Q8 -4 20 -4L19 5 0 21 -19 5Z", PAPER)
        out += path("M-6 12H6L0 20Z", INK)
        return out + circle(-10, 2, 2.8, INK) + circle(10, 2, 2.8, INK)
    out = path("M-23 -20L-10 -14Q0 -19 10 -14L23 -20 21 0C22 26 -22 26 -21 0Z", "#255075")
    for x in (-9, 9):
        out += circle(x, -1, 8.5, PAPER) + circle(x, -1, 4, INK)
    return out + path("M-5 5H5L0 12Z", "#ffb52b")


def key_tag(lake, shown):
    out = path("M-32-66H32L61-25 42 87H-42L-61-25Z", "#61462e")
    out += path("M-32-72H32L61-31 42 81H-42L-61-31Z", "#ffdf90", "#d9a64a", 2)
    out += circle(0, -58, 6, "#644a33", "#daa958", 3)
    out += path("M-18-66A18 18 0 0 1 18-66Q18-54 0-58", stroke="#795531", sw=5)
    out += path("M-18-66A18 18 0 0 1 18-66Q18-54 0-58", stroke="#ffdb8b", sw=2)
    out += circle(0, -80, 7, "#674b37") + circle(-1, -82, 5, "#cf9a58")
    out += text(0, -23, "Cabin", 23, "#583726", 700, "middle", SERIF)
    out += line(-34, -13, 34, -13, "#96562b", 1)
    if shown:
        out += group(emblem(lake), "translate(0 18) scale(1.2)")
        out += text(0, 64, "C-71" if lake else "C-17", 20, "#6c4024", 700, "middle", MONO)
    return out


def view(lake):
    out = rect(0, 0, 122, 92, "#9bd7e1", 4) + circle(97, 21, 12, "#fff6b4")
    out += path("M0 40L28 8 57 39 72 24 103 51 122 36V77H0Z", "#658999")
    out += path("M15 23L28 8 41 22 31 19 27 23 24 19Z", PAPER)
    out += path("M0 59Q22 44 58 54T122 47V92H0Z", "#6e9958")
    for x, y in ((10, 61), (22, 55), (106, 60)):
        out += path(f"M{x} {y-33}l-10 31h20Z", "#24574d")
    out += rect(42, 41, 42, 21, "#a35834")
    out += path("M34 43L61 22 92 43Z", "#643125")
    out += rect(49, 49, 9, 13, "#492a23") + rect(67, 47, 11, 8, "#ffdd80")
    if lake:
        out += path("M0 70Q38 64 88 69L122 67V92H0Z", "#227dad")
        out += path("M10 75H40M47 84H75M85 76H112", stroke="#b4e3ff", sw=3)
    else:
        out += path("M49 62Q62 65 40 71T27 92H52Q35 80 55 75T58 62Z", "#e1c67d")
    return out


def draw(side, changed):
    if side:
        out = bg("#f6f5ed") + line(16, 120, 304, 120, "#c8d4d3", 1)
        for i, lake in enumerate((False, True)):
            y = 60 + i*120
            out += group(view(lake), f"translate(14 {y-46})")
            out += text(150, y-7, "Cabin", 22, INK, 700)
            if not changed:
                out += text(150, y+22, "C-71" if lake else "C-17", 19, MUTED, 400, font=MONO)
                out += group(emblem(lake), f"translate(272 {y}) scale(1.26)")
        return out
    out = bg("#5b3831")
    for y in range(0, 240, 16):
        out += path(f"M0 {y}q40 6 120 1t200 0", stroke="#704238", sw=3)
    for i, x in enumerate((83, 237)):
        out += group(key_tag(i == 0, not changed), f"translate({x} 120) rotate({-6 if i else 5})")
    return out
