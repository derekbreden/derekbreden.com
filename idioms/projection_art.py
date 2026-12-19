"""A camera shared by the projection comparisons, with +z up and +y toward the front."""

from math import asin, cos, degrees, dist, radians, sin, sqrt

from ink import bg, circle, group, line, pair, path, rect

ISO = (45, degrees(asin(1 / sqrt(3))))
DI = (45, 17.5)
TRI = (28.8, 33.4)


class Camera:
    def __init__(self, angles, scale, screen=(160, 120), center=(0, 0, 0), distance=None):
        yaw, elevation = map(radians, angles)
        self.c, self.s = cos(yaw), sin(yaw)
        self.up, self.forward = cos(elevation), sin(elevation)
        self.scale = scale
        self.screen = screen
        self.center = center
        self.distance = distance

    def point(self, xyz):
        x, y, z = (a - b for a, b in zip(xyz, self.center))
        across = x * self.c - y * self.s
        toward = x * self.s + y * self.c
        down = toward * self.forward - z * self.up
        k = self.scale
        if self.distance:
            depth = toward * self.up + z * self.forward
            k *= self.distance / (self.distance - depth)
        return self.screen[0] + k * across, self.screen[1] + k * down

    def face(self, vertices, fill, edge="none", width=1):
        points = " ".join("%.2f,%.2f" % self.point(v) for v in vertices)
        return path("M" + points + "Z", fill, edge, width)

    def line(self, a, b, color, width):
        return line(*self.point(a), *self.point(b), color, width)

    def box(self, start, end, palette, edge="none", width=1):
        a, b, c = start
        x, y, z = end
        top, front, side = palette
        result = self.face([(a, y, c), (x, y, c), (x, y, z), (a, y, z)], front, edge, width)
        if self.distance:
            eye = self.center[0] + self.distance * self.s * self.up
            wall = a if eye < a else x if eye > x else None
        else:
            wall = x if self.s else None
        if wall is not None:
            result += self.face([(wall, b, c), (wall, y, c), (wall, y, z), (wall, b, z)], side, edge, width)
        return result + self.face([(a, b, z), (x, b, z), (x, y, z), (a, y, z)], top, edge, width)


def die(camera):
    out = bg("#22213d")
    out += camera.face([(4, 3, 0), (116, 3, 0), (116, 102, 0), (4, 102, 0)], "#15152a")
    enamel = ("#ffc4af", "#f36d5d", "#b3314a")
    out += camera.box((0, 0, 0), (100, 100, 100), enamel, "#471d38", 1.6)
    # The die's faces give three local coordinate systems for the circular pips.
    for origin, right, down, pips, inset in [
        ((0, 0, 100), (100, 0, 100), (0, 100, 100), [(50, 50)], "#e79083"),
        ((0, 100, 100), (100, 100, 100), (0, 100, 0), [(26, 26), (74, 74)], "#ff9e81"),
        ((100, 100, 100), (100, 0, 100), (100, 100, 0), [(26, 26), (50, 50), (74, 74)], "#ef6a64"),
    ]:
        u, v = camera.point(origin)
        r, s = camera.point(right)
        a, b = camera.point(down)
        transform = f"matrix({(r-u)/100} {(s-v)/100} {(a-u)/100} {(b-v)/100} {u} {v})"
        face = rect(5, 5, 90, 90, "none", 8, inset, 2)
        for x, y in pips:
            radius = 16 if len(pips) == 1 else 12
            face += circle(x, y + 2, radius, inset)
            face += circle(x, y, radius, "#322036")
            face += circle(x, y + 2, radius - 3, "#51253e")
        out += group(face, transform)
    return out


def shop(camera):
    box, face = camera.box, camera.face
    out = bg("#d8e8dd")
    out += face([(-12, -13, -7), (130, -13, -7), (130, 130, -7), (-12, 130, -7)], "#a3c5b9")
    out += box((-14, -14, -7), (120, 122, 0), ("#fff1cc", "#d09d71", "#967260"))
    for k in range(0, 120, 20):
        out += camera.line((k, 100, 0), (k, 122, 0), "#d7b998", 1)
        out += camera.line((100, k, 0), (120, k, 0), "#d7b998", 1)
    out += face([(100, 0, 0), (118, 0, 0), (118, 113, 0), (100, 100, 0)], "#e3c8a5")
    out += box((0, 0, 0), (100, 100, 100), ("#ffe4a3", "#ffbc60", "#ce6450"), "#784239", 1)
    out += box((0, 0, 90), (100, 100, 100), ("#ffe7aa", "#fff6d8", "#e5a06a"))
    out += face([(9, 9, 100), (91, 9, 100), (91, 91, 100), (9, 91, 100)], "#ba6854")
    out += face([(14, 16, 100), (91, 16, 100), (91, 91, 100), (14, 91, 100)], "#e69d65")
    for x in (26, 55):
        out += box((x, 25, 100), (x+23, 62, 105), ("#fff0c7", "#af734c", "#734639"))
        out += face([(x+3, 28, 105), (x+20, 28, 105), (x+20, 59, 105), (x+3, 59, 105)], "#437e89")
        out += face([(x+5, 29, 105), (x+18, 29, 105), (x+18, 39, 105), (x+5, 52, 105)], "#91cfd0")

    def panel(x, y, z, w, h, color, side=False):
        if side:
            return face([(x, y, z), (x, y+w, z), (x, y+w, z+h), (x, y, z+h)], color)
        return face([(x, y, z), (x+w, y, z), (x+w, y, z+h), (x, y, z+h)], color)

    paneling = "#20636a"
    glass = "#23405b"
    out += panel(0, 100, 0, 100, 20, paneling)
    out += panel(100, 0, 0, 100, 13, "#243e50", True)
    for y in (10, 53):
        z = 20 if y == 10 else 0
        out += panel(100, y, z, 37, 74-z, "#ffe3a7", True)
        out += panel(100, y+3, z, 31, 71-z, paneling, True)
        out += panel(100, y+7, z+12, 23, 55-z, glass, True)
        out += panel(100, y+7, 54, 23, 10, "#5da2a5", True)
        out += panel(100, y+7, 50, 23, 3, paneling, True)
    out += circle(*camera.point((100, 81, 27)), 2.2, "#ffce72")
    out += panel(7, 100, 15, 86, 57, "#fff6d6")
    out += panel(10, 100, 19, 80, 53, glass)
    for x in (13, 40, 67):
        out += panel(x, 100, 22, 20, 38, "#397488")
        out += face([(x, 100, 57), (x+20, 100, 57), (x+20, 100, 50), (x, 100, 30)], "#87cccb")
    out += box((6, 100, 16), (94, 106, 21), ("#fffbdf", "#ffe1a1", "#ce8058"))
    for i in range(9):
        a = 5 + i * 10
        color, hem = ("#fff6d6", "#f9d394") if i % 2 else ("#fc544a", "#be3242")
        out += face([(a, 100, 81), (a+10, 100, 81), (a+10, 122, 67), (a, 122, 67)], color, color, .5)
        out += panel(a, 122, 60, 10, 7, hem)
    for y in (12, 26, 40):
        out += box((102, y, 0), (116, y+13, 13), ("#684537", "#c76c45", "#a64941"))
        out += box((101, y-1, 11), (117, y+14, 25 if y != 26 else 30), ("#aaca4f", "#619544", "#276e58"))
    return out


def measure(camera):
    vertex = camera.point((100, 100, 100))
    ends = [(0, 100, 100), (100, 0, 100), (100, 100, 0)]
    colors = ["#ffd044", "#52f1e7", "#ff78c4"]
    ink = "#16172e"
    out = rect(6, 193, 124, 42, ink, 6)
    for i, (end, color) in enumerate(zip(ends, colors)):
        tip = camera.point(end)
        out += line(*vertex, *tip, ink, 9) + line(*vertex, *tip, color, 5)
        out += circle(*tip, 4, color, ink, 2)
        y = 202 + 12 * i
        out += rect(14, y - 3, round(dist(vertex, tip), 2), 6, color)
    return out + circle(*vertex, 4, "#ffffff", ink, 2)


def cube_view(angles, side, changed):
    camera = Camera(angles, 1.06 if side else 1.13, (168, 111), (50, 50, 50))
    result = shop(camera) if side else die(camera)
    return result + (measure(camera) if changed else "")


def cube_preview(angles, title):
    return pair(cube_view(angles, 0, True), cube_view(angles, 1, False)), title
