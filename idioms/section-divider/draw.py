from ink import *


def groceries():
    milk = path("M-23-24L-14-38H19L27-24V41H-23Z", PAPER, "#5081a2", 2)
    milk += rect(-15, -42, 35, 8, "#458bbd", 1)
    milk += path("M13-24L19-34 27-24V41H13Z", "#a1cbe0") + rect(-23, -24, 36, 6, "#458bbd")
    milk += path("M-5-10C-9 0-17 6-15 13C-11 25 3 20 5 13C6 6-1 0-5-10Z M-23 29H13V41H-23Z", "#458bbd")

    apple = path("M1-17C-28-37-44-3-23 26Q-13 39 0 32Q15 39 23 26C43 0 29-38 1-17Z", "#ed442c")
    apple += path("M1-15Q-6-22-3-32", stroke="#77432d", sw=5)
    apple += path("M2-23Q6-42 26-40Q20-20 2-23Z", "#66a944")
    apple += path("M-21 3Q-23-7-15-11", stroke="#ffa18d", sw=5)

    carrot = path("M-31 37Q-26-2-12-17C5-33 32-10 15 9Q0 26-31 37Z", "#f88f24")
    carrot += path("M-4-19L-5-38Q3-43 8-29Q13-49 22-42L18-27Q40-44 39-29L26-19Q48-19 32-11L16-5Z", "#47934b")
    carrot += path("M-15-8L-7-2M-22 9L-15 14M3 17L-2 12", stroke="#be5014", sw=3)
    return milk, apple, carrot


def bag(color):
    return (path("M-11-12V-19A11 11 0 0 1 11-19V-12", stroke=color, sw=5)
            + path("M-21-14H21L25 24H-25Z", color)
            + path("M16-14L11 24H25L22-14Z", "#00000025"))


def draw(side, changed):
    if side:
        out = bg("#f7f3e9") + rect(13, 9, 294, 222, "#fffdfa", 10)
        for i, item in enumerate(groceries()):
            y = 48 + i * 72
            out += group(item, f"translate(150 {y}) scale(.65)")
            out += rect(217, y-12, 66, 8, "#98aba6", 4) + rect(217, y+5, 39, 7, "#cdd8d3", 4)
        out += group(bag("#3a75ac"), "translate(62 50)")
        out += group(bag("#a64e72"), "translate(62 195)")
        y = 84 + changed*72
        return out + line(27, y, 292, y, "#4b6464", 5)
    out = bg("#414547")
    for y in (0, 206):
        out += rect(0, y, 320, 34, "#97a6a9")
        out += rect(0, y+4, 320, 19, "#d7deda") + rect(0, y+26, 320, 8, "#6e797e")
    for x in (6, 184):
        out += line(x, 34, x, 206, "#292e31", 2)
    for i, item in enumerate(groceries()):
        out += group(item, f"translate({59+i*101} 120) rotate({[7, -12, 8][i]}) scale(1.02)")
    bar = rect(-8, -82, 22, 170, "#25292b", 5)
    bar += rect(-10, -84, 21, 168, "#d08b22", 4) + rect(-10, -84, 16, 168, "#ffd65c", 4)
    for y in (-74, 65):
        bar += rect(-10, y, 21, 9, "#755422")
    return out + group(bar, f"translate({109+changed*102} 120) rotate(1)")
