from ink import *


def leaf(simple):
    green = "#267052"
    out = ""
    if simple:
        out = path("M0 -109Q-122 -9 0 75Q122 -9 0 -109Z", "#84be51", green, 5)
    else:
        edges = []
        for sign in (-1, 1):
            half = []
            for i in range(1, 15):
                t = i / 15
                width = 209 * t * (1-t) ** .6
                y = -109 + 184 * t
                half.append(f"L{sign*(width+4):.1f} {y-4:.1f}l{-sign*7} 10")
            edges.append("M0 -109" + "".join(half) + "L0 75Z")
        for edge, color in zip(edges, ("#95c850", "#60a94d")):
            out += path(edge, color, green, 3)
        for sign in (-1, 1):
            for i in range(8):
                y = -44 + i*15
                width = (21, 32, 43, 50, 58, 60, 56, 46)[i]
                veins = path(f"M0 {y}Q{width*.62:.1f} {y-14} {width} {y-41}", stroke="#327844", sw=3)
                for j in (1, 2, 3):
                    x = width * j / 5
                    v = y - j * 6
                    veins += path(f"M{x:.1f} {v}q3 -8 2 -18m1 18q7 0 12 -4", stroke="#c2dc78", sw=1.6)
                out += group(veins, f"scale({sign} 1)")
    out += line(0, -72, 0, 110, green, 7)
    if not simple:
        out += line(-2, -66, -2, 106, "#d9e779", 2)
    return group(out, "translate(160 120) rotate(40) scale(1.08)")


def lime(simple):
    cream = "#fffbd4"
    out = circle(0, 0, 96, "#40914c")
    if simple:
        out += circle(0, 0, 80, "#c6de4a")
        for angle in range(0, 360, 60):
            out += group(line(0, 0, 0, -77, cream, 7), f"rotate({angle})")
    else:
        out += circle(0, 0, 86, cream)
        for angle in range(0, 360, 5):
            out += group(circle(0, -91, 1.6, "#89bb48"), f"rotate({angle})")
        for i in range(9):
            segment = path("M-4 -10L-23 -69Q-24 -74 -17 -76Q0 -81 17 -76Q24 -74 23 -69L4 -10Q0 -4 -4 -10Z",
                           "#abc957" if i % 2 else "#bcd445")
            for j in range(-3, 4):
                for radius in range(32 if abs(j) < 2 else 46, 75, 14):
                    juice = path(f"M0 {-radius}q-5 7 0 12q5 -7 0 -12", "#e4ee8d" if (j+i)%2 else "#d2e66b")
                    segment += group(juice, f"rotate({j*5})")
            if i in (1, 4, 6):
                segment += path("M-2 -20Q-16 -46 -4 -46Q6 -44 -2 -20Z", cream, "#93b347", 1.5)
            out += group(segment, f"rotate({i*40})")
        out += circle(0, 0, 6, "#d0df81")
    return group(out, "translate(160 120) rotate(16)")


def draw(side, changed):
    return bg("#fff0d7") + lime(changed) if side else bg("#e2f3e9") + leaf(changed)


def thumbnail():
    def row(side):
        image = lime if side else leaf
        out = bg("#fff0d7" if side else "#e2f3e9")
        for i in (0, 1):
            out += group(image(i), f"translate({-37+i*160} 32) scale(.73)")
        return out

    return (pair(row(0), row(1)),
            "A many-veined leaf beside a leaf with one vein. A slice of lime with seeds beside a simple ring with six spokes.")
