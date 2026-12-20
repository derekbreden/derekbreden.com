from ink import GOLD, INK, MUTED, PAPER, RUST, TEAL, bg, circle, group, line, pair, path, rect


def scissors(cx, cy, scale=1.0, stroke=INK):
    s = circle(-11, 11, 7.5, "none", stroke, 3.2)
    s += circle(11, 11, 7.5, "none", stroke, 3.2)
    s += line(-6, 5, 13, -15, stroke, 3.4)
    s += line(6, 5, -13, -15, stroke, 3.4)
    s += circle(0, -1.5, 2.3, stroke)
    return group(s, f"translate({cx} {cy}) scale({scale})")


def brush(cx, cy):
    s = path("M-7 18h14l-1.5-17h-11Z", INK)
    s += rect(-7, -5, 14, 7, GOLD, 1.5, INK, 1.8)
    s += path("M-8 -5C-10 -17 -5 -24 0 -26C5 -24 10 -17 8 -5Z", RUST, INK, 1.8)
    return group(s, f"translate({cx} {cy})")


def dots(cx, cy):
    return "".join(circle(cx + dx, cy, 5.5, INK) for dx in (-21, 0, 21))


def draw(side, changed):
    out = bg("#eae4d6")
    # Two adjacent drawer / button fronts across the top
    left_stroke = TEAL if changed else INK
    left_sw = 2.8 if changed else 2.0
    out += rect(19, 18, 135, 97, PAPER, 10, left_stroke, left_sw)
    out += rect(166, 18, 135, 97, PAPER, 10, INK, 2.0)

    if side == 0:
        # Craft cabinet: distinct scissors & brush emblems + identical drawer handles
        out += scissors(86.5, 58, 1.0, TEAL if changed else INK)
        out += brush(233.5, 59)
        out += line(64, 97, 109, 97, MUTED, 4.5)
        out += line(211, 97, 256, 97, MUTED, 4.5)
    else:
        # Drawing app: two identical three-dot tool buttons
        out += dots(86.5, 66)
        out += dots(233.5, 66)

    if changed:
        # Connector arrow from left entrance down to revealed tray
        out += line(86.5, 118, 86.5, 146, TEAL, 3.0)
        out += path("M79 139l7.5 8 7.5-8", "none", TEAL, 3.0)
        out += rect(19, 150, 135, 74, "#d9ece7", 10, TEAL, 2.4)
        out += scissors(86.5, 189, 1.05, INK)
        out += '<rect x="166" y="150" width="135" height="74" rx="10" fill="#e2ddd0" stroke="#b9b5aa" stroke-width="1.8" stroke-dasharray="5 5"/>'
    else:
        # Closed resting shelf below
        out += rect(19, 136, 282, 86, "#dfd9ca", 10, "#c8c2b3", 1.5)
        out += line(44, 179, 276, 179, "#c8c2b3", 2.0)
        out += circle(86.5, 179, 5, "#c8c2b3")
        out += circle(233.5, 179, 5, "#c8c2b3")
    return out


def thumbnail():
    return (
        pair(draw(0, True), draw(1, True)),
        "The left cabinet drawer bears scissors and opens straight to them; the app shows two identical three-dot buttons before revealing the scissors.",
    )
