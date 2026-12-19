from math import cos, pi, sin

from ink import bg, pair
from projection_art import Camera


def ground(camera, left, back, right, front, color):
    return camera.face([(left, back, 0), (right, back, 0), (right, front, 0), (left, front, 0)], color)


def gate(camera, y):
    box = camera.box
    yellow = ("#fff19d", "#ffc838", "#cf753a")
    dark = ("#667380", "#28293a", "#1c2133")
    out = ground(camera, -69, y, 76, y+11, "#26283a")
    for x in (-65, 65):
        out += box((x-8, y-6, 0), (x+8, y+6, 13), dark)
        out += box((x-5, y-4, 13), (x+5, y+4, 40), yellow)
    out += box((-75, y-6, 37), (75, y+6, 57), yellow)
    for row in (0, 1):
        for i in range(16):
            x = -64 + i*8
            z = 39 + 8*row
            out += camera.face([(x, y+6, z), (x+8, y+6, z), (x+8, y+6, z+8), (x, y+6, z+8)],
                               "#fffdf3" if (i+row) % 2 else "#202235")
    return out


def car(camera):
    def box(start, end, palette):
        x, y, z = start
        a, b, c = end
        return camera.box((x, y-19, z), (a, b-19, c), palette)

    tire = ("#292a39", "#171726", "#232137")
    red = ("#ff6247", "#d4283b", "#b03843")
    x = -22
    out = ground(camera, x-16, -40, x+22, 10, "#28273a")
    for y in (-19, 13):
        for a in (x-17, x+9):
            out += box((a, y, 1), (a+8, y+14, 12), tire)
    out += box((x-6, -31, 4), (x+6, -8, 10), red)
    out += box((x-16, -31, 4), (x+16, -26, 9), red)
    out += box((x-11, -11, 4), (x+11, 23, 14), red)
    out += box((x-7, -7, 14), (x+7, 14, 18), tire)
    out += box((x-5, -2, 18), (x+5, 9, 24), ("#c4faff", "#62b6db", "#265373"))
    out += box((x-17, 19, 16), (x+17, 26, 21), red)
    return out


def race(camera):
    out = bg("#6ec194")
    out += ground(camera, -59, -680, 59, 235, "#43485b")
    for x in (-59, 50):
        out += ground(camera, x, -680, x+9, 235, "#fff3d9")
        for y in range(-666, 226, 36):
            out += ground(camera, x, y, x+9, y+18, "#ea513f")
    for y in range(-666, 226, 40):
        out += ground(camera, -2, y, 2, y+18, "#eee5d6")
    for x in (-96, 89):
        out += ground(camera, x, -680, x+7, 235, "#4a9f84")
    return out + gate(camera, -91) + car(camera) + gate(camera, 104)


def topiary(camera, x, y):
    box = camera.box
    out = ground(camera, x-8, y-3, x+24, y+7, "#408578")
    out += box((x-10, y-10, 0), (x+10, y+10, 10), ("#ffba7a", "#df6450", "#aa4351"))
    out += box((x-12, y-12, 9), (x+12, y+12, 13), ("#ffd398", "#ff8d63", "#d25746"))
    out += camera.face([(x-9, y-9, 13), (x+9, y-9, 13), (x+9, y+9, 13), (x-9, y+9, 13)], "#663339")
    out += box((x-3, y-3, 13), (x+3, y+3, 33), ("#714242", "#873f39", "#422c33"))
    shades = ["#84b854", "#aaca55", "#609b4f", "#2b8060", "#195963", "#266e60", "#31785b", "#6ca652"]
    ring = [(x+16*cos(i*pi/4), y+16*sin(i*pi/4), 32) for i in range(8)]
    for i in [4, 5, 6, 7, 3, 0, 1, 2]:
        out += camera.face([ring[i], ring[(i+1) % 8], (x, y, 55)], shades[i], shades[i], .6)
    return out


def garden(camera):
    out = bg("#73b892")
    for x in (-119, 98):
        out += ground(camera, x, -680, x+21, 235, "#68ab87")
    out += ground(camera, -40, -680, 40, 235, "#fcdfb2")
    for x in (-42, 38):
        out += ground(camera, x, -680, x+4, 235, "#fff1d4")
    for y in range(-666, 222, 24):
        out += ground(camera, -38, y, 38, y+2, "#e7b487")
        x = -12 if y % 48 == 6 else 12
        out += ground(camera, x-1, y, x+1, y+24, "#e7b487")
    for y in (-95, 0, 95):
        for x in (-64, 64):
            out += topiary(camera, x, y)
    return out


def draw(side, changed):
    camera = Camera((0, 35), 1.15, screen=(160, 117), center=(0, 0, 10), distance=320 if changed else None)
    return garden(camera) if side else race(camera)


def thumbnail():
    return pair(draw(0, False), draw(1, True)), (
        "Two racing gates span the same width. Across a garden path, matching trees get smaller in the distance.")
