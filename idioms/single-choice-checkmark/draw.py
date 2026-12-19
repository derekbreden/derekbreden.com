from ink import bg, circle, line, path, rect, text, INK, PAPER, SERIF, TEAL


def draw(side, changed):
    fg = PAPER if side else INK
    tint = "#f4c85b" if side else TEAL
    s = bg("#22263c" if side else "#f4d7c6")
    if side:
        s += rect(150, 13, 156, 214, PAPER, 4)
        s += text(169, 44, "CHAPTER I", 15, TEAL, 700, font=SERIF)
        words = ("The fog", "lifted at", "dawn.", "We set", "out.") if changed else ("The fog lifted", "at dawn. We", "set out.")
        for i, row in enumerate(words):
            s += text(169, 80 + i*(31 if changed else 23), row, 25 if changed else 17, INK, font=SERIF)
    else:
        s += path("M192 131 L270 131 231 218 Z", "#dc8d42", "#92482b")
        s += path("M195 138 L256 160 M209 165 L245 178 M206 157 L263 139 M217 180 L251 164 M224 194 L243 186", stroke="#a34d28", sw=3)
        s += circle(231, 115, 40, "#cf6137")
        if changed:
            s += circle(231, 79, 40, "#fdf2cd") + circle(231, 49, 37, "#dd6890")
        for x, y in [(205, 8), (214, -9), (241, 0), (255, -7), (224, 15)]:
            s += line(x, y+(49 if changed else 115), x+5, y+(55 if changed else 121), "#69372f", 3)
    s += text(20, 44, "Type size" if side else "Cone size", 22, fg, 700)
    for i, label in enumerate(("Small", "Medium", "Large")):
        y = 93 + i*50
        s += line(18, y-31, 137, y-31, "#646679" if side else "#c79981", 1)
        s += text(18, y, label, 20, fg, 700 if i == 2*changed else 400)
        if i == 2*changed:
            s += path(f"M110 {y-8} l9 9 16 -20", stroke=tint, sw=5)
    return s
