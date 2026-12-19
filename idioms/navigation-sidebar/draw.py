from ink import bg, circle, group, line, path, rect, text, INK, PAPER, SERIF

NAMES = ("Reef", "Shore", "Marsh")


def specimen(crab, dark):
    light = "#ffefa9"
    if crab:
        red, shade = ("#fc874a", "#f26636") if dark else ("#e36936", "#942d1e")
        half = path("M-36 -2 Q-72 -10 -67 -35 M-35 3 L-59 5 -68 21 M-31 11 L-49 20 -52 39 M-23 16 L-36 32 -31 45",
                    stroke=shade, sw=6)
        half += path("M-67 -29 Q-89 -38 -74 -60 L-66 -44 -52 -57 Q-42 -31 -67 -29", red, shade, 2)
        half += line(-11, -15, -15, -28, shade, 5) + circle(-15, -28, 6, light) + circle(-15, -29, 3, INK)
        shell = path("M-42 -12 Q0 -37 42 -12 Q39 23 0 24 Q-39 23 -42 -12", red, shade)
        return half + group(half, "scale(-1 1)") + shell + path("M-32 -8 Q0 -23 32 -8", stroke=light, sw=3)
    red, shade = ("#ffa549", "#8f451e") if dark else ("#f79837", "#964019")
    fins = path("M-38 2 L-68 -20 Q-60 1 -68 22 Z M-25 -16 Q-11 -50 19 -23 Z M-12 18 L3 38 17 20 Z", red, shade)
    body = path("M-46 1 Q9 -59 63 0 Q15 55 -46 1", red, shade)
    bars = path("M-25 -14 Q-31 1 -22 16 L-10 22 Q-20 2 -13 -21 Z M5 -27 Q-1 -7 10 27 L24 24 Q11 2 18 -26 Z", light)
    eye = circle(41, -6, 6, INK) + circle(43, -8, 2, "white")
    return fins + body + bars + eye + path("M7 3 Q-16 -6 -13 7 Q-9 17 7 3", red, shade)


def animal(i, dark=False):
    if i == 0:
        return group(specimen(False, dark), "scale(.46)")
    if i == 1:
        return group(specimen(True, dark), "translate(0 3) scale(.36)")
    frog = path("M-24 0Q-22-12 0-12T24 0Q24 15 0 15T-24 0", "#83bc55", "#315b3a")
    for x in (-13, 13):
        frog += circle(x, -9, 9, "#83bc55", "#315b3a")
        frog += circle(x, -9, 6, PAPER) + circle(x, -9, 3, INK)
    return frog + path("M-11 4Q0 12 11 4", stroke="#254d31", sw=2.5)


def draw(side, changed):
    if not side:
        s = bg("#12636d") + rect(0, 0, 98, 240, "#0a3443")
        for i, label in enumerate(NAMES):
            y = 6 + 78*i
            if i == changed:
                s += rect(6, y, 86, 72, "#87f0d0", 7)
            s += group(animal(i, i != changed), f"translate(49 {y+25})")
            s += text(49, y+64, label, 18, INK if i == changed else "white", 700, "middle")
        s += path("M98 210 Q153 179 216 200 T320 190 V240 H98 Z", "#0e4a58")
        s += path("M98 222 Q166 193 211 216 T320 214 V240 H98Z", "#0c3d4b")
        for x, y, r in [(285, 61, 6), (269, 44, 4), (280, 21, 3), (154, 103, 3)]:
            s += circle(x, y, r, "none", "#88d4cf", 1.8)
        return s + group(specimen(changed, True), "translate(209 132) scale(1.15)")
    s = bg("#c2b190") + rect(17, 18, 219, 215, "#806c54", 5)
    for i, color in enumerate(("#92d1ce", "#f3c9a5", "#d2df9e")):
        y = 15 + 70*i
        s += rect(186, y, 121, 66, PAPER if i == changed else color, 7, "#806c54")
        s += group(animal(i), f"translate(264 {y+23})")
        s += text(264, y+59, NAMES[i], 17, INK, 700, "middle", SERIF)
    s += rect(14, 12, 207, 212, PAPER, 4, "#806c54")
    s += rect(219, 16+70*changed, 5, 64, PAPER)
    for y in range(28, 222, 21):
        s += circle(26, y, 4, "#78674b") + line(9, y+2, 26, y-1, INK, 4)
    s += text(125, 46, "Shore crab" if changed else "Reef fish", 23, INK, 700, "middle", SERIF)
    s += line(50, 59, 201, 59, "#ad9871", 1)
    s += group(specimen(changed, False), "translate(127 128) scale(1.03)")
    s += line(50, 191, 201, 191, "#ad9871", 1)
    return s + text(125, 212, "Plate 12" if changed else "Plate 3", 15, INK, 400, "middle", SERIF)


def thumbnail():
    return (draw(0, False) + group(draw(1, True), "translate(320 0)"),
            "A fish is selected in the kiosk’s left column. A crab is selected in the field guide’s right tabs.")
