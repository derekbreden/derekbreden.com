from ink import *


def dahlia():
    out = rect(-50, -50, 100, 100, "#15585b")
    out += path("M-50-35Q-17-39 0-8Q-30-3-50-35 M50-49Q48-15 20-5Q15-33 50-49 M14 50L0 17Q31 25 44 50Z", "#47956f")
    petal = "M0 1C-13-12-8-39 0-44C10-34 11-14 0 1Z"
    for scale, fill in [(1, "#d34131"), (.81, "#ff7654"), (.58, "#ffc072"), (.35, "#ef623b")]:
        ring = "".join(group(path(petal, fill), f"rotate({angle})") for angle in range(0, 360, 30))
        out += group(ring, f"rotate({scale * 80}) scale({scale})")
    return out + circle(0, 0, 7, GOLD)


def backup(changed):
    out = bg("#eeefe9")
    out += rect(19, 57, 116, 132, "#c7ceca", 5)
    out += rect(19, 53, 116, 132, "white", 5)
    out += group(dahlia(), "translate(77 111)")
    out += line(146, 86, 179, 86, "#b3c2c2", 8)
    out += line(146, 86, 179 if changed else 157, 86, TEAL if changed else RUST, 8)
    out += path("M178 74L190 86 178 98", stroke=TEAL if changed else "#a4b5b7", sw=7)
    cloud = "M-35 24A21 21 0 0 1-37-18A30 30 0 0 1 20-21A23 23 0 0 1 32 24Z"
    out += group(path(cloud, "#477e9c"), "translate(254 75)")
    out += circle(270, 102, 25, TEAL if changed else RUST, "#eeefe9", 4)
    if changed:
        return out + path("M260 103l7 7 14-17", stroke=PAPER, sw=5)
    out += path("M262 94l16 16m0-16-16 16", stroke=PAPER, sw=5)
    out += rect(192, 145, 110, 61, TEAL, 25)
    out += path("M263 177a16 16 0 1 1-7-15l7 5", stroke=PAPER, sw=5)
    return out + path("M263 153V167H249", stroke=PAPER, sw=5)


def printer(changed):
    out = bg("#24263f")
    out += rect(74, 20, 172, 86, "#5a6187", 5)
    out += rect(87, 12, 146, 62, "#a8aecb", 1)
    out += rect(95, 6, 130, 62, "#e6e8f0", 1)
    out += rect(33, 62, 254, 99, "#697398", 12)
    out += rect(33, 50, 254, 102, "#bfc5e0", 12)
    out += rect(68, 98, 184, 44, "#464e71", 6)
    out += rect(78, 109, 164, 26, "#20263d", 4)
    out += circle(253, 73, 8, TEAL if changed else RUST)
    out += rect(60, 69, 34, 7, "#555e7e", 3)
    if changed:
        out += rect(105, 116, 110, 116, PAPER)
        return out + group(dahlia(), "translate(160 170) scale(.96)")
    out += path("M89 116H216L234 128 215 139 230 151 209 170 218 198 182 177 163 198 140 188 118 218 105 186 81 181 95 154 76 145 105 130Z", PAPER)
    out += path("M89 116L115 145 95 154 76 145 105 130Z M95 154L106 184 120 165 142 189 117 142Z M143 116L173 146 165 168 211 148 215 139 234 128 216 116 181 123Z M170 158L182 177 163 198Z", "#cad0df")
    out += path("M119 218L117 176 140 188Z M164 168L152 133 185 150Z M143 116L181 123 172 146Z M81 181L106 184 95 154Z", "#929fb7")
    out += path("M245 120L297 210H193Z", "#ffae5e", "#24263f", 7)
    return out + line(245, 152, 245, 174, INK, 9) + circle(245, 190, 5.5, INK)


def draw(side, changed):
    return printer(changed) if side else backup(changed)
