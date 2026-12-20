from ink import GOLD, INK, PAPER, RUST, SANS, TEAL, bg, circle, line, path, rect, text


def draw(side, changed):
    out = bg("#eae4d6")
    # Clean card surface: 274 x 208 at (23, 16)
    out += rect(23, 16, 274, 208, PAPER, 12, INK, 2.4)

    if side == 1 and changed:
        # Inventory terminal leaves the list for a dedicated single-value screen
        out += path("M58 46H38M46 38l-8 8 8 8", "none", INK, 3.0)
        out += circle(160, 74, 14, GOLD, INK, 2.4)
        out += rect(92, 114, 136, 62, "#eef6f4", 10, TEAL, 3.2)
        out += text(151, 157, "8", 34, INK, 700, "middle", SANS)
        out += line(171, 128, 171, 162, TEAL, 3.0)
        return out

    rows = (
        (56, TEAL, 108, "4"),
        (120, GOLD, 92, "8"),
        (184, RUST, 116, "2"),
    )
    for idx, (y, dot, bar_w, num) in enumerate(rows):
        if idx > 0:
            out += line(38, y - 32, 282, y - 32, "#e1ddd0", 1.6)
        out += circle(56, y, 12, dot, INK, 2.2)
        out += rect(82, y - 5.5, bar_w, 11, "#cfd5d2", 5.5)
        if side == 0 and changed and idx == 1:
            out += rect(216, y - 22, 66, 44, "#eef6f4", 8, TEAL, 3.2)
            out += text(242, y + 10, num, 28, INK, 700, "middle", SANS)
            out += line(260, y - 12, 260, y + 12, TEAL, 2.8)
        else:
            out += text(249, y + 10, num, 28, INK, 700, "middle", SANS)
    return out
