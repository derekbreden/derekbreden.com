from ink import bg, circle, group, line, path, rect, text, INK, PAPER, SERIF

NAMES = ("Reef", "Shore", "Marsh")


def specimen(crab, dark):
    red, shade = ("#fc874a", "#b63d26") if dark else ("#e36936", "#942d1e")
    light = "#ffefa9"
    if crab:
        half = path("M-36 -2 Q-72 -10 -67 -35 M-35 3 L-59 5 -68 21 M-31 11 L-49 20 -52 39 M-23 16 L-36 32 -31 45",
                    stroke=shade, sw=6)
        half += path("M-67 -29 Q-89 -38 -74 -60 L-66 -44 -52 -57 Q-42 -31 -67 -29", red, shade, 2)
        half += line(-11, -15, -15, -28, shade, 5) + circle(-15, -28, 6, light) + circle(-15, -29, 3, INK)
        shell = path("M-42 -12 Q0 -37 42 -12 Q39 23 0 24 Q-39 23 -42 -12", red, shade)
        return half + group(half, "scale(-1 1)") + shell + path("M-32 -8 Q0 -23 32 -8", stroke=light, sw=3)
    fins = path("M-38 2 L-68 -20 Q-60 1 -68 22 Z M-25 -16 Q-11 -50 19 -23 Z M-12 18 L3 38 17 20 Z", red, shade)
    body = path("M-46 1 Q9 -59 63 0 Q15 55 -46 1", red, shade)
    bars = path("M-25 -14 Q-31 1 -22 16 L-10 22 Q-20 2 -13 -21 Z M5 -27 Q-1 -7 10 27 L24 24 Q11 2 18 -26 Z", light)
    eye = circle(41, -6, 6, INK) + circle(43, -8, 2, "white")
    return fins + body + bars + eye + path("M7 3 Q-16 -6 -13 7 Q-9 17 7 3", red, shade)


def draw(side, changed):
    if not side:
        s = bg("#12636d") + rect(0, 0, 116, 240, "#0a3443")
        s += text(17, 38, "TANKS", 16, "#aadfd9", 700)
        for i, label in enumerate(NAMES):
            y = 85 + i * 51
            if i == changed:
                s += rect(8, y-31, 100, 45, "#87f0d0", 7)
            s += text(19, y, label, 22, INK if i == changed else "white", 700)
        s += path("M116 210 Q153 179 216 200 T320 190 V240 H116 Z", "#0e4a58")
        s += path("M116 222 Q166 193 211 216 T320 214 V240 H116Z", "#0c3d4b")
        for x, y, r in [(285, 61, 6), (269, 44, 4), (280, 21, 3), (154, 103, 3)]:
            s += circle(x, y, r, "none", "#88d4cf", 1.8)
        return s + group(specimen(changed, True), "translate(219 132) scale(1.12)")
    s = bg("#c2b190") + rect(17, 18, 219, 215, "#806c54", 5)
    for i, color in enumerate(("#92d1ce", "#f0ab7c", "#bfd086")):
        y = 32 + 60*i
        s += rect(186, y, 114, 53, PAPER if i == changed else color, 7, "#806c54")
        s += text(259, y+33, NAMES[i], 19, INK, 700, "middle", SERIF)
    s += rect(14, 12, 207, 212, PAPER, 4, "#806c54")
    s += rect(219, 33+60*changed, 5, 51, PAPER)
    for y in range(28, 222, 21):
        s += circle(26, y, 4, "#78674b") + line(9, y+2, 26, y-1, INK, 4)
    s += text(125, 46, "Shore crab" if changed else "Reef fish", 23, INK, 700, "middle", SERIF)
    s += line(50, 59, 201, 59, "#ad9871", 1)
    s += group(specimen(changed, False), "translate(127 128) scale(1.03)")
    s += line(50, 191, 201, 191, "#ad9871", 1)
    return s + text(125, 212, "Plate 12" if changed else "Plate 3", 15, INK, 400, "middle", SERIF)
