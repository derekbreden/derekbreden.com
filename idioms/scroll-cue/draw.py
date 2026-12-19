from ink import *


def fruit(i):
    color = ["#e76837", "#e9b644", "#c8455a", "#8cb45e"][i]
    body = [
        circle(0, 4, 28, color),
        path("M-29 14Q-30-6-10-15T25-16Q34-11 27-6Q31 9 11 23T-25 24Q-35 25-29 14Z", color),
        path("M0-19C34-34 35 7 19 25Q11 35 0 30Q-14 34-21 21C-36-4-23-30 0-19Z", color),
        path("M-26 15Q-25-24 19-22Q27-25 26-16Q25 19-17 27Q-28 29-26 15Z", color)
    ][i]
    return (body
            + path("M-18 0Q-15-10-9-11", stroke="#fff4bd", sw=4)
            + path("M0-19Q-3-41 21-36Q16-19 0-19", "#296342")
            + path("M1-19L-5-31", stroke="#593823", sw=3))


def draw(side, changed):
    names = ["Orange", "Lemon", "Apple", "Lime"]
    out = bg("#f7e6d0" if side else "#e9efe3")
    out += text(14, 33, "Pick a fruit" if side else "Fruit box", 25, "#60312b" if side else "#25462f", 700)
    for i in range(1 if changed else 0, 4):
        pos = i-changed
        if side:
            tile = rect(0, 0, 112, 156, "#fffaf1", 12)
            tile += group(fruit(i), "translate(56 60) scale(1.32)")
            tile += text(56, 134, names[i], 20, "#60312b", 700, "middle")
            out += group(tile, f"translate({14+pos*123} 57)")
        else:
            tile = rect(0, 0, 292, 67, "#fffff6", 9)
            tile += group(fruit(i), "translate(39 34) scale(.8)")
            tile += text(81, 41, names[i], 21, INK, 700)
            tile += path("M261 27l7 7-7 7", stroke=TEAL, sw=3)
            out += group(tile, f"translate(14 {48+pos*82})")
    return out
