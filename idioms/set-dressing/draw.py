from prop_art import *


def bell():
    out = oval(0, 0, 77, 11, "#a96546")
    out += rect(-68, -18, 136, 18, EDGE, 7)
    out += rect(-61, -15, 122, 5, "#795158", 2)
    out += rect(-6, -86, 12, 19, "#faac36", 2, EDGE, 4)
    out += rect(-18, -94, 36, 12, GOLD, 5, EDGE, 4)
    out += path("M-55 -27C-55 -90 55 -90 55 -27Z", "#ffc241", EDGE, 4)
    out += path("M5 -72Q51 -67 53 -27H22Q36 -48 5 -72", "#d57825")
    out += path("M-40 -43Q-36 -55 -23 -58", stroke="#fff7cf", sw=8)
    out += rect(-62, -30, 124, 13, GOLD, 5, EDGE, 4)
    out += line(-54, -24, -13, -24, "#fff5be", 4)
    return out


def plant():
    out = oval(0, 0, 39, 6, "#ac7550")
    for angle, scale in [(-62, .94), (63, .95), (-29, 1.1), (18, 1.2), (48, .81), (-13, .74)]:
        leaf = path("M0 0Q-24 -23 0 -63Q24 -23 0 0Z", "#205149", "#173c3f", 2)
        leaf += path("M0 0Q-24 -23 0 -63Z", "#76ad52")
        out += group(leaf, f"translate(0 -45) rotate({angle}) scale({scale})")
    out += path("M-31 -43H31L24 -2H-24Z", "#cf5538", EDGE, 3)
    out += rect(-35, -53, 70, 16, "#f58650", 3, EDGE, 3)
    out += line(-20, -30, -17, -12, "#ff9b64", 4)
    return out


def soda_shop():
    out = ""
    for x in range(0, 320, 32):
        stripe = "#df5136" if x % 64 else CREAM
        out += path(f"M{x} 0h32v23a16 16 0 0 1 -32 0Z", stripe, EDGE, 2)
    out += place(plant(), 261, 158, .86)
    for x, y, colors in [(31, 49, BERRY), (69, 56, ORANGE)]:
        out += oval(x, y+110, 31, 6, "#ac7550")
        out += place(bottle(colors), x, y, .73)
    return out


def suitcase(color):
    out = rect(-16, -12, 32, 22, "none", 5, EDGE, 5)
    out += rect(-54, 0, 108, 60, color, 9, EDGE, 3)
    for x in (-35, 26):
        out += rect(x, 0, 9, 60, "#995136", 2, EDGE, 2)
        out += rect(x-2, 14, 13, 11, GOLD, 2, EDGE, 2)
    return out


def hotel():
    out = rect(120, 13, 183, 86, "#764043", 6, EDGE, 4)
    for x in [151, 211, 271]:
        out += rect(x-23, 21, 46, 70, "#492e3b", 3)
        out += path(f"M{x-4} 47v35h17v-6h-7v-6h7v-6h-9V47Z", "#ffca4c")
        out += circle(x, 41, 12, "none", "#ffca4c", 6)
        out += circle(x, 34, 4, CREAM)
    out += oval(56, 167, 54, 7, "#ac7550")
    out += place(suitcase("#cd6139"), 56, 113, .89)
    out += place(suitcase("#588c9b"), 55, 64, .8)
    out += group(rect(41, 79, 28, 17, CREAM, 2, EDGE, 2), "rotate(-16 55 87)")
    return out


def draw(side, changed):
    out = bg("#c2dfd2") + rect(0, 135, 320, 105, "#ecb675")
    out += rect(0, 221, 320, 19, "#ae6248") + rect(0, 212, 320, 9, "#ffdc97")
    if not changed:
        out += hotel() if side else soda_shop()
    return out + place(bell(), 160, 197)
