from colorsys import hls_to_rgb
from math import sin, cos, radians

from prop_art import *


def color(hue, light=.55, saturation=.84):
    return "#%02x%02x%02x" % tuple(round(255*c) for c in hls_to_rgb(hue / 360, light, saturation))


def wheel(base, accent):
    out = circle(0, 0, 43, PAPER, EDGE, 2)
    for i in range(24):
        arc = path("M30 -4A30 30 0 0 1 30 4", stroke=color(i*15), sw=12)
        out += group(arc, f"rotate({i*15})")
    ends = [(30*cos(radians(h)), 30*sin(radians(h))) for h in (base, accent)]
    out += line(*ends[0], *ends[1], EDGE, 3)
    for (x, y), hue in zip(ends, (base, accent)):
        out += circle(x, y, 8, color(hue), EDGE, 2) + circle(x, y, 5.8, "none", PAPER, 1.7)
    return place(out, 266, 52)


def cabinet(base, accent):
    dark = color(base, .27, .59)
    front = color(base, .48, .60)
    out = bg(dark)
    out += rect(0, 0, 320, 23, "#f9eac7") + rect(0, 23, 320, 8, "#d3b593")
    out += rect(0, 38, 320, 60, front, 3)
    for x, knob in [(-16, 32), (163, 288)]:
        out += rect(x, 104, 173, 145, front, 3)
        out += rect(x+12, 116, 149, 139, "none", 2, dark, 3)
        out += circle(knob+1, 144, 12, dark)
        out += circle(knob, 141, 10, CREAM, EDGE, 3)
    out += rect(44, 56, 154, 18, CREAM, 6, EDGE, 4)
    out += path("M69 66Q69 46 87 46H160Q176 46 176 66V192H69Z", color(accent, .39), EDGE, 4)
    out += path("M74 65Q74 46 89 46H156Q144 51 144 65L152 205H60Z", color(accent), EDGE, 4)
    out += path("M84 64L76 161", stroke=color(accent, .72), sw=7)
    out += path("M66 177H148M65 190H149", stroke=CREAM, sw=6)
    return out


def harbor(base, accent):
    out = bg(color(base, .43, .58))
    for y in range(15, 240, 41):
        for x in range((y % 2)*46-33, 350, 100):
            out += path(f"M{x} {y}q12 -10 24 0t24 0t24 0", stroke=color(base, .55, .55), sw=5)
    ring = circle(3, 8, 72, "none", color(base, .29, .56), 49)
    ring += circle(0, 0, 72, "none", EDGE, 52)
    ring += circle(0, 0, 72, "none", color(accent), 44)
    stripe = path("M-20 -92A94 94 0 0 1 20 -92L11 -49A50 50 0 0 0 -11 -49Z", "#fff7d8")
    for angle in range(0, 360, 90):
        ring += group(stripe, f"rotate({angle})")
    ring += path("M-83 4Q-83 -63 -20 -80", stroke="#fff9de99", sw=7)
    return out + place(group(ring, "rotate(30)"), 126, 121)


def draw(side, changed):
    base = 175 if side else 210
    accent = (210 if side else 175) if changed else (base + 180) % 360
    picture = harbor if side else cabinet
    return picture(base, accent) + wheel(base, accent)
