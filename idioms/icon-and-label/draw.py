from ink import bg, circle, group, line, path, rect, text, PAPER, INK, SERIF

BLUE = "#274dab"


def draw(side, changed):
    if side:
        s = bg("#282b39")
        s += rect(15, 14, 290, 137, PAPER, 2)
        for x in range(25, 300, 17):
            for y in range(24, 150, 17):
                s += circle(x, y, 1, "#cac2ad")
        s += path("M91 106 L227 102 Q211 125 191 126 L109 130 Z", "#5065c9", INK)
        s += path("M158 99 L160 31 M160 38 L108 97 155 95 Z", "#ffad54", INK)
        s += path("M169 45 Q194 64 207 94 L170 94 Z", "#fa7058", INK)
        s += path("M73 137 Q86 131 102 135 T138 135 M188 132 Q201 127 216 131 T252 131", stroke=BLUE, sw=3)
        fill, ink, verb = "#fff2b5", INK, "Undo"
    else:
        s = bg("#dae9f4") + rect(14, 14, 292, 137, "white", 10)
        s += circle(51, 50, 20, "#e2a578") + text(51, 57, "M", 20, INK, 700, "middle")
        s += text(82, 57, "Mae Ellis", 20, INK, 700)
        s += line(30, 81, 290, 81, "#dcdfeb", 1)
        s += text(32, 121, "Sailing on Sunday?", 24, INK, font=SERIF)
        fill, ink, verb = BLUE, "white", "Reply"
    width = 64 if changed else 166
    s += rect(160-width/2, 166, width, 58, fill, 10)
    arrow = path("M-20 0 L-4 -15 V-6 Q19 -6 20 17 Q13 4 -4 5 V14 Z", ink)
    s += group(arrow, f"translate({160 if changed else 112} 194)")
    return s if changed else s + text(146, 203, verb, 23, ink, 700)
