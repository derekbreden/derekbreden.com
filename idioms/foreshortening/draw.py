from math import cos, pi, sin

from ink import bg, pair, path
from projection_art import Camera


def bridge(camera):
    box = camera.box
    grass = ("#b5d64f", "#b96a44", "#804544")
    edge = ("#b5d64f", "#659743", "#50864c")
    wood = ("#ffce7a", "#a75a38", "#80392e")
    post = ("#ffe0a0", "#814232", "#612f31")
    out = camera.face([(-138, -42, -34), (154, -42, -34), (154, 70, -34), (98, 70, -34),
                       (98, 47, -34), (-79, 47, -34), (-79, 70, -34), (-138, 70, -34)], "#218999")
    for x in (-144, 90):
        out += box((x, -62, -34), (x+54, 62, -5), grass)
        out += box((x, -62, -8), (x+54, 62, 1), edge)
        for y in (-43, 32):
            out += box((x+17, y, 1), (x+36, y+14, 8), ("#e2ed68", "#7eb140", "#56974c"))
    for y in (-32, 23):
        out += box((-90, y, -12), (90, y+9, -3), post)
    for i in range(10):
        x = i*18 - 90
        out += box((x, -41, -4), (x+17, 41, 2), wood, "#753e32", .85)
    for y in (-38, 38):
        for x in (-95, 95):
            out += box((x-7, y-7, 1), (x+7, y+7, 34), post)
            out += box((x-8, y-8, 25), (x+8, y+8, 32), ("#ff7450", "#e3383b", "#992842"))
        a, b, c = [camera.point(v) for v in [(-95, y, 27), (0, y, -5), (95, y, 27)]]
        out += path("M%.1f %.1fQ%.1f %.1f %.1f %.1f" % (*a, *b, *c), stroke="#673337", sw=2.8)
    return out


def pencil(camera):
    def ring(x, radius):
        radius *= 1.22
        return [(x, radius*cos(i*pi/4), radius*sin(i*pi/4)) for i in range(9)]

    def section(x, r, end, radius, colors):
        a, b = ring(x, r), ring(end, radius)
        return "".join(camera.face([a[i], a[i+1], b[i+1], b[i]], color, color, .55)
                       for i, color in zip((2, 1, 0, 7, 6), colors)
                       if cos((i+.5)*pi/4) * camera.c * camera.up + sin((i+.5)*pi/4) * camera.forward > 0)

    barrel = ("#fff3bc", "#ffe891", "#ffca3c", "#f39330", "#a74139")
    brass = ("#f3fde8", "#feffec", "#afd2c9", "#6196a7", "#42687d")
    rose = ("#ffe8b7", "#ffb493", "#ff7266", "#ba4363", "#963659")
    out = section(-141, 18, -113, 18, rose)
    out += section(-113, 19, -80, 19, brass)
    for x in (-109, -102, -91, -84):
        out += section(x, 20, x+2, 20, ("#8caab3", "#bad5cd", "#618496", "#345367", "#27374a"))
    out += section(-80, 18, 91, 18, barrel)
    out += section(91, 18, 128, 6, ("#fffecc", "#fff3c6", "#f4c781", "#cb804e", "#955347"))
    out += section(128, 6, 146, 0, ("#d2baa1", "#a2949c", "#655876", "#483e5c", "#130e2f"))
    return out


def art(side, changed, y=120, scale=1):
    camera = Camera((66 if changed else 0, 18), scale, (160, y))
    return bridge(camera) if side else pencil(camera)


def backdrop(side):
    if not side:
        out = bg("#e5deff")
        for y in range(12, 240, 24):
            out += path(f"M0 {y}h320", stroke="#c8bdef", sw=1.2)
        return out
    out = bg("#48b9c2")
    for y in range(6, 245, 28):
        for x in range(y % 48 - 28, 320, 68):
            out += path(f"M{x} {y}h17m6 0h6", stroke="#89dcd5", sw=2)
    return out


def draw(side, changed):
    return backdrop(side) + art(side, changed)


def thumbnail():
    def compare(side):
        return backdrop(side) + art(side, False, 53, .86) + art(side, True, 164, .86)
    return pair(compare(0), compare(1)), (
        "A pencil and a plank bridge each look shorter when they point toward you.")
