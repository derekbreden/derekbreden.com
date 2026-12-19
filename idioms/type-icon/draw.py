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


def draw(side, changed):
    covers = (firefly() if changed else "", moon())
    songs = ("Firefly", "Blue Moon")
    if side:
        out = bg("#241d36") + text(16, 35, "Singles", 25, PAPER, 700)
        for x, title, art in zip((16, 168), songs, covers):
            out += group(art or notes(), f"translate({x} 51)")
            out += text(x, 217, title, 21, PAPER, 700)
        return out
    out = bg("#f8f7fc") + text(16, 35, "Files", 25, INK, 700)
    out += text(306, 34, "Cover", 17, MUTED, 400, "end")
    page = path("M6 2H25L38 15V42H6Z", "#b5423a") + path("M25 2V15H38Z", "#ffb6a6")
    page += path("M13 23H31M13 30H26", stroke=PAPER, sw=3)
    for i, name in enumerate(("Firefly.mp3", "Blue Moon.mp3", "Lyrics.pdf")):
        y = 48 + i * 63
        out += line(16, y, 304, y, "#d7d4e1", 1)
        icon = group(notes(), "scale(.33)") if i < 2 else page
        out += group(icon, f"translate(15 {y + 9})")
        out += text(72, y + 39, name, 21)
        if i < 2 and covers[i]:
            out += group(covers[i], f"translate(256 {y + 7}) scale(.36)")
    return out
