from prop_art import *

NAVY = "#182339"
METAL = "#516584"


def gauge():
    out = rect(0, 0, 108, 44, "#081528", 9, "#c2e6e3", 3)
    for i in range(5):
        out += rect(11+i*18, 9, 14, 26, "#58fcdf" if i < 3 else "#2e4860", 2)
    return out


def tap(overlay):
    out = bg("#e4d6ae")
    for x in range(0, 320, 48):
        out += line(x, 0, x, 152, "#cbb986", 2)
    for y in range(12, 152, 48):
        out += line(0, y, 320, y, "#cbb986", 2)
    out += rect(0, 152, 320, 88, "#fff0d0") + rect(0, 225, 320, 15, "#368379")
    out += oval(218, 202, 86, 10, "#cdb287")
    pipe = "M79 84V75C79 6 221 6 221 75V135"
    out += path(pipe, stroke=NAVY, sw=33) + path(pipe, stroke="#344564", sw=25)
    out += path("M71 80C71 8 213 8 213 76V115", stroke="#72839a", sw=6)
    out += rect(56, 81, 46, 23, NAVY, 6)
    out += rect(61, 85, 36, 10, METAL, 3)
    out += rect(155, 113, 132, 86, "#35435e", 11, NAVY, 5)
    out += rect(148, 189, 146, 12, METAL, 3, NAVY, 4)
    for x in [165, 277]:
        out += circle(x, 123, 3, "#aebdd0")
    if not overlay:
        out += place(gauge(), 167, 131)
    out += oval(78, 210, 42, 7, "#cdb287")
    out += place(drink(ORANGE), 79, 129, .79)
    return out


def moon(overlay):
    out = bg("#202049")
    for x, y, r in [(17, 95, 2), (28, 31, 2), (51, 122, 3), (90, 85, 2), (69, 16, 1),
                    (308, 29, 2), (216, 16, 2), (244, 114, 2), (286, 135, 3), (85, 42, 3)]:
        out += circle(x, y, r, PAPER)
    out += circle(278, 61, 28, "#619bde", "#d6f2ff", 3)
    out += path("M254 51Q265 31 283 36L276 49L267 58ZM303 67Q299 85 278 86L277 69L292 60Z", "#60d9bc")
    out += path("M0 137L37 148L90 129L223 164L282 142L320 156V240H0Z", "#aaa0c7")
    out += path("M0 165L68 182L137 136L232 173L300 160L320 175V240H0Z", "#796e9e")
    out += oval(31, 202, 23, 8, "#574b74") + oval(290, 185, 12, 5, "#574b74")
    background = out
    out = oval(173, 224, 95, 10, "#52486e")
    for x in (111, 169):
        out += rect(x, 161, 39, 56, "#e8e8d8", 12, NAVY, 4)
        out += rect(x-5, 202, 49, 22, "#687186", 7, NAVY, 4)
    for x in (73, 209):
        out += rect(x+2, 149, 32, 40, "#ec753b", 14, NAVY, 4)
        out += rect(x, 100, 36, 67, "#f5eed9", 16, NAVY, 4)
        out += rect(x+2, 127, 32, 14, "#f07d3a")
    out += rect(94, 61, 28, 29, "#ef8335", 8, NAVY, 4)
    out += circle(160, 73, 56, "#fcf6e2", NAVY, 5)
    out += path("M147 20Q115 43 130 88L114 99Q86 43 147 20", "#b8b9c9")
    out += path("M117 56Q160 42 203 56", stroke="#ec783a", sw=8)
    out += rect(195, 61, 28, 29, "#b9c9d8", 7, NAVY, 4)
    out += circle(209, 75, 7, "#ec783a")
    out += rect(93, 95, 134, 95, "#e4dfcc", 16, NAVY, 5)
    out += rect(100, 102, 120, 71, "#687894", 11, NAVY, 4)
    for x in (111, 209):
        out += circle(x, 181, 3, NAVY)
    if not overlay:
        out += place(gauge(), 106, 115)
    return background + place(out, 24, 0)


def draw(side, changed):
    scene = moon(changed) if side else tap(changed)
    if changed:
        scene += place(gauge(), 13, 12)
    return scene


def thumbnail():
    return (pair(draw(0, False), draw(1, True)),
            "A glowing gauge is built into a soda tap. An astronaut’s gauge floats in the corner of the screen.")
