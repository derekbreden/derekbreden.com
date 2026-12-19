from ink import *


def butterfly(i):
    dark = "#303437"
    color = ["#ef8040", "#3398ca"][i]
    light = ["#ffcf64", "#83dfdb"][i]
    wing = path("M2 3Q25-41 67-46C70-21 56-7 43-2C67 30 25 64 4 21Z", dark)
    wing += path("M6 2Q30-33 57-37Q47-12 28-5L16 0Z M9 8L35 4Q52 25 28 35Q17 36 9 8", color)
    wing += path("M10 0L44-25 21 0Z M14 10L31 12 27 27Z", light)
    wing += path("M4 6L34-31M7 5L53-19M7 4L38 23M7 5L19 35", stroke=dark, sw=1.5)
    for x, y in [(61, -34), (57, -24), (50, -15), (40, 30), (31, 39), (22, 40)]:
        wing += circle(x, y, 2.3, PAPER)
    wing += path("M1-7Q4-16 10-19", stroke=dark, sw=1.5)
    return wing + group(wing, "scale(-1 1)") + rect(-4, -10, 8, 39, dark, 4)


def wrench():
    outline = "M-9-27C-30-40-24-64-12-69V-48L0-42 12-48V-69C26-59 27-36 9-27L8 34A20 20 0 1 1-8 34Z"
    out = group(path(outline, "#546b7c"), "translate(3 3)") + path(outline, "#ccdde5", "#f0f5f7", 1.3)
    out += rect(-5, -25, 10, 55, "#7c96a5", 4) + line(-3, -20, -3, 26, "#5b7682", 2)
    out += path("M-11 46L0 40 11 46V58L0 64-11 58Z", "#263b4b", "#7c96a5", 2)
    return group(out, "rotate(25)")


def draw(side, changed):
    out = bg("#1a2e3b" if side else "#f7efdc")
    out += text(14, 29, "Wrenches" if side else "Wingspan", 21, PAPER if side else "#503d2b", 700,
                font=SANS if side else SERIF)
    for i, x in enumerate((83, 237)):
        out += rect(x-72, 42, 144, 146, "#263b4b" if side else "#fffaf0", 5,
                    "#4d6575" if side else "#dbccb2")
        artwork = wrench() if side else butterfly(i)
        scale = .5 if changed and not i else 1
        out += group(artwork, f"translate({x} 115) scale({scale})")
        measurement = (["90 mm", "180 mm"] if side else ["2 cm", "4 cm"])[i]
        out += text(x, 218, measurement, 20, PAPER if side else "#503d2b", 700, "middle", MONO if side else SERIF)
    return out
