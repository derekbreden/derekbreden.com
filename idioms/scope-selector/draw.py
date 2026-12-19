from ink import bg, circle, line, path, rect, text, INK, PAPER, SERIF, GOLD

NAVY = "#182a48"
SEA = "#4ba9c4"


def draw(side, changed):
    ink, card, fg = (INK, "#fffdf6", "#e1ddc8") if side else (PAPER, "#344767", NAVY)
    s = bg(fg)
    s += rect(16, 14, 288, 63, card, 7)
    if side:
        s += path("M31 41 L49 30 67 41 Z M31 60 H67", ink, ink)
        for x in [36, 49, 62]:
            s += line(x, 46, x, 57, ink, 5)
        field, value = "Library branch", "Bay" if changed else "Hill"
    else:
        s += path("M31 35 h13 l5 5 h18 v21 h-36 Z", GOLD) + line(34, 45, 64, 45, NAVY)
        field, value = "Project folder", "Sea Cave" if changed else "Night Train"
    s += text(80, 36, field, 15, ink) + text(80, 64, value, 23, ink, 700)
    s += path("M268 43 l8 8 8 -8", stroke=ink, sw=3)
    s += rect(16, 87, 288, 41, "white", 20) + circle(41, 104, 8, "none", INK)
    s += line(47, 110, 54, 117) + text(68, 115, "Moon", 21, INK)
    if side:
        s += rect(24, 141, 61, 84, "#a54326" if changed else NAVY)
        s += circle(55, 176, 18, PAPER) + rect(28, 141, 2, 84, "#e4ac6f")
        for i in range(3):
            y = 188+i*7
            s += path(f"M31 {y} q11 -9 24 0 t28 0", stroke=SEA if changed else GOLD)
        s += text(100, 176, "Moon Tides" if changed else "Moon Atlas", 25, INK, 700, font=SERIF)
        return s + text(101, 204, "Shelf C7" if changed else "Shelf B2", 18)
    s += rect(16, 141, 102, 83, "#aa4534" if changed else SEA, 2)
    s += circle(55, 181, 27, GOLD)
    if changed:
        s += path("M16 191 Q41 207 65 184 T118 184 V224 H16 Z", NAVY)
        s += path("M18 200 Q41 216 65 193 T115 193", stroke=SEA, sw=4)
    else:
        s += path("M16 172 H61 V185 H82 V206 H16 Z M71 179 h7 v10 h-7 Z M16 214 H118 V224 H16 Z", NAVY)
        for i in range(3):
            s += rect(20+i*14, 177, 9, 10, PAPER) + circle(31+i*19, 206, 7, NAVY)
    s += text(132, 179, "Moon poster", 22, PAPER, 700)
    return s + text(133, 205, "Sea Cave" if changed else "Night Train", 18, PAPER)
