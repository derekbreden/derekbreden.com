from ink import *


def drink(cold):
    if cold:
        return (path("M-14-11H14L11 17H-11Z", "#a87247", INK, 1.5)
                + path("M-12-6H12L11 2H-11Z", "#efd4a0")
                + path("M-17-11H17M3-11L6-19H12", stroke=INK, sw=3)
                + path("M-8-6l5-2 2 4-6 2Z M1-3l4-5 3 4-4 3Z", PAPER))
    return (path("M8-2Q23-5 15 6L9 10", stroke=INK, sw=2.5)
            + path("M-13-4H11Q11 14-1 14Q-13 14-13-4Z", "#e69c58", INK, 1.5)
            + path("M-17 15H16M-6-9Q-3-11-6-15M2-9Q5-11 2-15", stroke=INK, sw=2))


def draw(side, changed):
    out = bg("#f8f5ed" if side else "#745037")
    if not side:
        out += rect(8, 8, 304, 224, "#223833", 3, "#996a49", 4)
    for cold, title in enumerate(("Hot", "Iced")):
        y = cold*106
        if not changed:
            if side:
                out += rect(0, y+11, 320, 32, "#e5e9df")
                out += text(16, y+34, title, 20, TEAL, 700)
            else:
                out += text(160, y+41, title, 24, "#ffcd7b", 700, "middle", SERIF)
                out += path(f"M46 {y+33}h64m100 0h64", stroke="#c7ae80", sw=1)
        for j, item in enumerate(("Latte", "Mocha")):
            by = y + 70 + 33*j
            price = "$" + str(3 + cold + j)
            if side:
                out += group(drink(cold), f"translate(35 {by-7}) scale(.75)")
                out += text(64, by, item, 19, INK, 700) + text(257, by, price, 18, INK, 400, "end")
                out += circle(287, by-6, 11, TEAL)
                out += path(f"M282 {by-6}h10m-5-5v10", stroke=PAPER, sw=2)
            else:
                out += text(35, by, item, 20, PAPER, 400, font=SERIF) + text(283, by, price, 20, PAPER, 400, "end", SERIF)
                for x in range(123, 248, 10):
                    out += circle(x, by-2, 1.3, "#a2b5a8")
    return out
