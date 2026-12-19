from ink import *


def stamp(paper, kind):
    out = rect(-60, -77, 120, 154, PAPER)
    for x in range(-55, 56, 10):
        out += circle(x, -77, 3, paper) + circle(x, 77, 3, paper)
    for y in range(-70, 71, 10):
        out += circle(-60, y, 3, paper) + circle(60, y, 3, paper)
    if kind == 0:
        out += rect(-50, -67, 100, 134, "#d7ddd8")
        out += rect(-31, -25, 62, 50, "none", 6, "#879994", 4)
        out += circle(15, -10, 5.5, "#879994")
        return out + path("M-24 17L-8 -10 6 8 13 -1 24 17Z", "#879994")
    if kind < 0:
        out += rect(-50, -67, 100, 134, "#e5a048")
        out += circle(16, -30, 23, "#fff2a6")
        out += path("M-50-3L-11-47 38 7 50-5V67H-50Z", "#b94538")
        out += path("M-50 24L-20 11 37 28 50 20V67H-50Z", "#712b3a")
        return out + path("M-50 44L-14 37 50 48V67H-50Z", "#452c41")
    out += rect(-50, -67, 100, 134, "#33668a")
    out += circle(-21, -36, 17, "#ffe5b8")
    out += path("M-50 23Q-14-17 11 4T50 8V67H-50Z", "#5dc9c1")
    out += path("M-50 42Q-29 8 0 26T50 21V67H-50Z", "#18506a")
    return out + path("M-50 61Q-14 34 5 47T50 38V67H-50Z", "#112e40")


def badge(done):
    out = circle(0, 0, 38, "#354854" if done else TEAL, PAPER, 5)
    if done:
        out += rect(-19, -15, 38, 30, "none", 4, PAPER, 3)
        out += path("M-13 9L-5 -4 6 9Z", PAPER) + circle(9, -6, 3.5, PAPER)
        out += line(-19, -19, 19, 19, "#354854", 10)
        return out + line(-19, -19, 19, 19, PAPER, 4)
    for i, shade in enumerate(["#3a8481", "#559995", "#77ada6", "#96c0b9",
                               "#b7d7d2", "#cfe9e2", "#e6f8ef", PAPER]):
        out += group(line(0, -13, 0, -24, shade, 6), f"rotate({45*i})")
    return out


def draw(side, changed):
    paper = "#efe6d3" if side else "#1e443e"
    out = bg(paper)
    if side:
        out += rect(42, 18, 236, 204, "#b9aa90", 10)
        out += rect(42, 14, 236, 204, "#d1c4ac", 10)
        out += group(stamp("#d1c4ac", 0), "translate(152 114)")
        return out + group(badge(changed), "translate(218 167)")
    for i in [-1, 0, 1]:
        out += group(stamp(paper, i), f"translate({160+i*146} 120)")
    return out + rect(92, 34, 136, 172, "none", 2, "#d9b975", 1.5)


def thumbnail():
    def scan(done):
        art = bg("#d1c4ac") + group(stamp("#d1c4ac", 0), "translate(147 120) scale(1.33)")
        return art + group(badge(done), "translate(228 164) scale(1.58)")

    return (pair(scan(False), scan(True)) + line(320, 0, 320, 240, "#b9aa90", 4),
            "The gray stamp stays put. A spinner gives way to a crossed-out picture when the search finds no scan.")
