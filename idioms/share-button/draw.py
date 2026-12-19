from ink import bg, circle, group, path, rect, GOLD, PAPER
from window_art import frame, poppies

PLUM = "#533848"
PINE = "#164e51"


def album():
    out = group(poppies(), "translate(0 0) scale(.48)")
    for x, y, sky, flower, center in [(139, 0, "#fedc87", "#cc532f", "#55232e"),
                                     (0, 75, "#7cbdb8", "#fcf4cd", "#e9b139")]:
        s = rect(0, 0, 129, 69, sky)
        s += path("M67 69L62 28M66 68Q91 43 107 54Q98 70 66 68", PINE, PINE, 4)
        for a in range(0, 360, 45):
            s += group(circle(62, 12, 11, flower), f"rotate({a} 62 29)")
        out += group(s + circle(62, 29, 13, center), f"translate({x} {y})")
    out += '<rect x="140" y="76" width="126" height="67" rx="6" fill="none" stroke="#9ad6c8" stroke-width="2.5" stroke-dasharray="7 5"/>'
    return out + path("M188 110h30m-15-15v30", stroke=PAPER, sw=6)


def envelope():
    s = path("M-88-9L-5-63Q0-66 5-63L88-9V60H-88Z", "#c98929")
    s += rect(-70, -46, 140, 86, "white", 3)
    s += group(poppies(), "translate(-64 -40) scale(.48)")
    s += path("M-88-9L0 32 88-9V60H-88Z", "#e9ab33")
    return s + path("M-88 60L-7 12Q0 9 7 12L88 60Z", "#ffcf6b")


def draw(side, changed):
    header = PINE if side else PLUM
    out = bg("#bacfcd" if side else "#ebcaa8") + frame(14, 11, 292, 214, header)
    if side:
        for x, y in [(0, 0), (17, 0), (0, 14), (17, 14)]:
            out += rect(32+x, 27+y, 14, 11, PAPER, 2)
    else:
        out += rect(32, 27, 31, 25, "none", 3, PAPER, 3)
        out += path("M33 51l11-14 8 8 4-4 6 10Z", PAPER) + circle(55, 34, 3, GOLD)
    out += rect(249, 16, 47, 46, GOLD if changed else PAPER, 10)
    out += path("M266 37h-6v17h25V37h-6M273 43V24m-8 8 8-8 8 8", stroke=header, sw=3)
    if not changed:
        return out + group(album() if side else poppies(), "translate(26 69)")
    out += path("M261 74l12-11 12 11Z", PAPER)
    out += rect(25, 73, 270, 140, PAPER, 7)
    if side:
        out += circle(76, 128, 22, PINE)
        out += path("M39 180Q39 154 76 154T113 180Z", PINE)
        out += path("M111 120h22m-11-11v22", stroke="#1f8170", sw=6)
        out += rect(144, 103, 142, 80, PINE, 5)
        return out + group(album(), "translate(148 107) scale(.5)")
    out += group(envelope(), "translate(128 144)")
    return out + path("M200 114h73m-22-21 22 21-22 21", stroke=PLUM, sw=8)
