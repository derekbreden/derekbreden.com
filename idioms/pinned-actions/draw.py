from ink import *


def cover(index):
    if index == 0:
        out = bg_square("#215b70") + circle(1, -9, 26, "#f9cf62")
        out += path("M-50 9Q-26-9 0 7T50 6V50H-50Z", "#d65f36")
        return out + path("M-50 19Q-24 42 0 24T50 30V50H-50Z", "#812e35")
    if index == 1:
        out = bg_square("#ffd77c")
        out += path("M-16 11Q9-14 5-34Q5-6 21 4", stroke="#27553f", sw=4)
        out += path("M6-26Q-20-43-35-21Q-5-10 6-26Z", "#448765")
        for x, y in [(-18, 17), (20, 10)]:
            out += circle(x, y, 18, "#b82244") + circle(x-6, y-6, 4, "#ffad8c")
        return out
    if index == 2:
        out = bg_square("#452565") + circle(-22, -20, 16, "#f5f0e6")
        out += circle(-15, -26, 14, "#452565")
        out += path("M-50 36L0-22 50 32V50H-50Z", "#ab83de")
        return out + path("M-50 20L0 38 35 8 50 19V50H-50Z", "#31174f")
    out = bg_square("#85e3c8")
    for a in range(0, 360, 45):
        out += group(path("M0 0C-32-50 32-50 0 0", PAPER), f"rotate({a})")
    return out + circle(0, 0, 12, GOLD)


def bg_square(color):
    return rect(-50, -50, 100, 100, color)


def jukebox(first):
    out = bg("#793528") + rect(11, 11, 298, 157, "#40282a", 10)
    for i in range(2):
        x = 85 + i*150
        out += rect(x-67, 21, 134, 137, PAPER, 3)
        out += rect(x-63, 25, 126, 129, "none", 1, "#aa664c")
        out += group(cover(first+i), f"translate({x} 89) scale(1.13)")
        out += rect(x-28, 148, 56, 13, "#a59f90", 3) + rect(x-27, 148, 54, 5, "#dedac8", 2)
    out += rect(0, 177, 320, 63, "#c9c2ae") + rect(0, 177, 320, 4, "#f2eee0")
    for x in [16, 304]:
        out += circle(x, 209, 6, "#948e82") + line(x-2, 211, x+2, 207)
    for i in range(2):
        x = 37+i*131
        out += rect(x, 190, 115, 43, "#6f6a5b", 7) + rect(x, 187, 115, 39, "#fff6d8", 7, INK)
        sign = -1 if i == 0 else 1
        out += group(path("M-11-11L8 0-11 11Z", INK), f"translate({x+57} 207) scale({sign} 1)")
    return out


def player(first):
    out = bg("#202034")
    for i in range(2):
        y = 45 + i*85
        out += group(cover(first+i), f"translate(52 {y}) scale(.68)")
        bars = [2, 5, 9, 15, 6, 10, 14, 8, 4, 7, 15, 12, 6, 10, 4, 8, 4, 16, 10, 5, 3]
        for j in range(len(bars)):
            h = bars[(j+(first+i)*7) % len(bars)]
            out += line(107+j*7, y-h, 107+j*7, y+h, "#bcbbdc", 4)
        for dy in [-9, 0, 9]:
            out += circle(274, y+dy, 2.6, "#b6b0ca")
    out += rect(299, 10, 8, 154, "#464560", 4)
    out += rect(299, 10 + first*39, 8, 76, "#c6c5eb", 4)
    out += rect(0, 175, 320, 65, "#403d5f")
    out += circle(160, 207, 25, "#8de0c6") + rect(151, 197, 6, 20, INK, 1) + rect(163, 197, 6, 20, INK, 1)
    skip = path("M-10 -10 L6 0 -10 10 Z M6 -10 h4 v20 h-4 Z", PAPER)
    return out + group(skip, "translate(229 207)") + group(skip, "translate(91 207) scale(-1 1)")


def thumbnail():
    pair = player(0) + group(player(1), "translate(320 0)")
    pair += rect(317, 0, 6, 240, "#afa9c8")
    arrow = "M288 130Q309 118 314 90T330 55M312 56L331 53 333 73"
    pair += path(arrow, stroke="#202034", sw=14) + path(arrow, stroke=GOLD, sw=7)
    return pair, ("The cherries scroll from the bottom of the queue to the top. "
                  "Pause and both skip buttons stay in the same place.")


def draw(side, changed):
    return jukebox(2*changed) if side else player(2*changed)
