from ink import *


def notes():
    purple = "#542d89"
    out = rect(0, 0, 136, 136, "#e6dbff", 10)
    out += path("M50 92V39L106 26V79M51 54L105 41", stroke=purple, sw=9)
    out += path("M50 39L106 26V41L50 54Z", purple)
    for x, y in ((38, 94), (94, 81)):
        out += group(circle(0, 0, 17, purple), f"translate({x} {y}) rotate(-20) scale(1 .77)")
    return out


def moon():
    night = "#11192f"
    out = rect(0, 0, 136, 136, "#254a88")
    out += circle(67, 60, 48, "#80c9f3") + circle(67, 60, 43, "#cdeef9")
    for x, y in ((16, 17), (119, 34), (21, 86), (97, 13), (108, 103)):
        out += path(f"M{x} {y - 6}l1 5 4 1-4 1-1 5-1-5-4-1 4-1Z", PAPER)
    out += path("M0 93L25 109V99L57 115H91L136 88V136H0Z", "#172f56")
    out += path("M45 117Q44 86 55 73Q47 64 49 59L48 43L59 51Q66 49 73 51L85 42"
                "L83 60Q84 68 77 73Q90 85 88 117Z", night)
    out += path("M72 114Q118 124 111 98C105 81 126 81 124 94", stroke=night, sw=7)
    return out + rect(0, 115, 136, 21, night)


def firefly():
    dark = "#103930"
    out = rect(0, 0, 136, 136, "#206959")
    for r, fill in ((51, "#428653"), (38, "#7eaf45"), (26, "#c5d751")):
        out += circle(57, 83, r, fill)
    for x, y, r in ((16, 60, 3), (44, 19, 2), (121, 72, 2), (106, 95, 4), (91, 16, 3)):
        out += circle(x, y, r, "#fffb95")
    out += path("M0 70Q34 87 37 125Q38 109 33 103Q49 113 53 136H0Z"
                "M136 68Q118 95 121 116Q108 103 89 105Q101 117 106 131Q82 115 61 136H136Z", dark)
    bug = path("M-5-10Q-14-19-11-26M5-10Q12-20 10-26", stroke=dark)
    bug += rect(-10, -13, 20, 44, dark, 10) + circle(0, 25, 12, "#fffda5")
    for direction in (-1, 1):
        wing = path("M3 1C25-40 48-15 31-3Q20 5 3 1Z", "#cbf9da", dark, 2)
        bug += group(wing, f"scale({direction} 1)")
    return out + group(bug, "translate(69 61) rotate(29)")


def waveform(index, color):
    samples = ((6, 10, 18, 11, 6, 10, 14, 8, 5, 5, 7, 16, 12, 7, 4, 9, 13, 8, 4),
               (5, 8, 6, 10, 8, 16, 12, 6, 9, 12, 6, 4, 6, 11, 18, 12, 7, 5, 4))
    return "".join(line(i * 7, -h, i * 7, h, color, 4) for i, h in enumerate(samples[index]))


def draw(side, changed):
    covers = (firefly() if changed else "", moon())
    if side:
        out = bg("#241d36")
        for i, x in enumerate((16, 168)):
            out += group(covers[i] or notes(), f"translate({x} 26)")
            out += group(waveform(i, "#cfbeee"), f"translate({x + 5} 201)")
        return out
    out = bg("#f8f7fc")
    for i, y in enumerate((42, 120, 198)):
        if i:
            out += line(16, y - 39, 304, y - 39, "#d7d4e1", 1)
        if i < 2:
            out += group(notes(), f"translate(14 {y - 29}) scale(.43)")
            out += group(waveform(i, "#67479a"), f"translate(94 {y})")
            if covers[i]:
                out += group(covers[i], f"translate(245 {y - 29}) scale(.43)")
            else:
                out += rect(245, y - 29, 58, 58, "#e6e4ee", 4)
                out += circle(274, y, 15, "none", "#c2bdd0", 5)
                out += path(f"M274 {y-15}a15 15 0 0 1 15 15", stroke="#67479a", sw=5)
        else:
            out += path("M21 169H50L66 185V227H21Z", "#b5423a")
            out += path("M50 169V185H66Z", "#ffb6a6")
            out += path("M31 196H55M31 207H50", stroke=PAPER, sw=4)
            out += path("M94 183H190M94 198H222M94 213H171", stroke="#867986", sw=6)
    return out


def thumbnail():
    return (pair(draw(0, True), draw(1, False)),
            "The file list marks both recordings with notes beside their covers. In the library the notes occupy a cover’s place.")
