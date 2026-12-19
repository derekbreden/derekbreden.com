from ink import *


def microphone(muted, paper, ink):
    out = rect(-8, -23, 16, 29, ink, 8)
    out += path("M-15-5V-1A15 15 0 0 0 15-1V-5 M0 14V22 M-8 22H8", stroke=ink, sw=4)
    if muted:
        out += line(-20, -20, 20, 20, paper, 10)
        out += line(-20, -20, 20, 20, ink, 4)
    return out


def console(muted):
    face = "#383c3b"
    out = bg("#534d44") + rect(8, 9, 304, 222, "#8a857b", 10)
    out += rect(11, 9, 298, 214, "#d0cbbb", 10)
    for x in (24, 296):
        for y in (22, 208):
            out += circle(x, y, 6, "#8a857b") + line(x-3, y+2, x+3, y-2)
    out += rect(37, 28, 246, 148, face, 8)
    out += line(160, 41, 160, 163, "#656965", 1)
    for i, color in enumerate(("#4de5ac", "#ff764f")):
        x = 100+120*i
        on = i == muted
        out += group(microphone(i, face, PAPER), f"translate({x} 72) scale(1.3)")
        out += circle(x, 137, 26, "#121a18", "#7a7d77", 2)
        out += circle(x, 137, 20, color if on else "#4d504f")
        out += circle(x-6, 131, 6, "#fffde8" if on else "#686967")
        if on:
            for a in [-65, -45, 45, 65]:
                out += group(line(0, -32, 0, -39, color, 3), f"translate({x} 137) rotate({a})")
    for i in range(17):
        out += rect(62+i*12, 189, 5, 18, "#605f54", 2)
    return out


def call(muted):
    backdrop = "#202944"
    hair = "#3b273a"
    skin = "#a75a3e"
    out = bg(backdrop) + circle(142, 120, 99, "#a4d8d1")
    out += path("M70 188Q86 153 142 153T214 188A99 99 0 0 1 70 188Z", GOLD)
    out += path("M93 126Q76 110 84 96Q67 74 90 61Q95 34 122 42Q147 25 163 43Q188 34 195 61Q220 70 201 96Q209 118 192 126Z", hair)
    out += rect(127, 130, 30, 47, "#924a37", 15)
    out += circle(97, 113, 10, skin) + circle(187, 113, 10, skin)
    out += path("M99 92Q122 97 133 75Q152 97 185 88V113C185 172 99 172 99 113Z", skin)
    for x in (121, 163):
        out += circle(x, 109, 16, "none", hair, 4) + circle(x, 109, 4, hair)
    out += line(137, 107, 147, 107, hair, 4)
    out += path("M132 133Q142 142 152 133", stroke=PAPER, sw=4)
    color = "#ba442e" if muted else TEAL
    out += circle(230, 173, 50, color, backdrop, 7)
    out += group(microphone(muted, color, PAPER), "translate(230 173) scale(1.35)")
    return out


def draw(side, changed):
    return call(changed) if side else console(changed)
