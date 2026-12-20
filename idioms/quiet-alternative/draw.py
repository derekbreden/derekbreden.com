from ink import GOLD, INK, PAPER, RUST, TEAL, bg, circle, line, pair, path, rect


def keypad_icon(x, y, fill=PAPER, size=3.4, gap=6.2):
    dots = []
    for r in range(3):
        for c in range(3):
            dots.append(rect(x + c * gap, y + r * gap, size, size, fill, 0.8))
    return "".join(dots)


def barcode_scanner(x, y, w, h, compact=False):
    s = rect(x, y, w, h, GOLD, 10)
    # Corner reticle brackets
    bx1, by1, bx2, by2 = x + 32, y + 16, x + w - 32, y + h - 16
    arm = 14 if compact else 18
    s += path(
        f"M{bx1} {by1 + arm}V{by1}H{bx1 + arm}"
        f"M{bx2 - arm} {by1}H{bx2}V{by1 + arm}"
        f"M{bx1} {by2 - arm}V{by2}H{bx1 + arm}"
        f"M{bx2 - arm} {by2}H{bx2}V{by2 - arm}",
        "none", INK, 2.8,
    )
    # Crisp vertical barcode stripes inside reticle
    bar_y = by1 + (10 if compact else 14)
    bar_h = (by2 - by1) - (20 if compact else 28)
    cx = x + w / 2
    bars = (
        (-54, 4), (-44, 7), (-31, 3), (-22, 8), (-8, 4),
        (2, 6), (14, 3), (23, 8), (37, 4), (47, 6),
    )
    for dx, bw in bars:
        s += rect(cx + dx, bar_y, bw, bar_h, INK, 1)
    # Horizontal red scan laser line
    mid_y = y + h / 2
    s += line(bx1 + 6, mid_y, bx2 - 6, mid_y, RUST, 2.8)
    return s


def draw(side, changed):
    out = bg("#eae4d6")
    # Kiosk bezel: 280 x 208 at (20, 16)
    out += rect(20, 16, 280, 208, INK, 14)

    if not changed:
        # Both kiosks start identically: loud barcode scanner + quiet keypad link underneath
        out += barcode_scanner(40, 34, 240, 128, compact=False)
        out += keypad_icon(118, 180, "#d4e3e0", 3.4, 6.0)
        out += line(145, 189, 202, 189, "#d4e3e0", 3.2)
        out += line(145, 198, 202, 198, "#8da3a0", 1.8)
        return out

    if side == 0:
        # Focused kiosk: scanner clears cleanly; 6-digit manual entry inherits the whole room
        out += path("M58 46H38M46 38l-8 8 8 8", "none", PAPER, 3.0)
        out += keypad_icon(262, 37, "#d4e3e0", 3.6, 6.2)
        for i in range(6):
            bx = 36 + i * 42
            out += rect(bx, 78, 36, 56, PAPER, 7)
            if i < 4:
                out += circle(bx + 18, 106, 5.2, INK)
            elif i == 4:
                out += line(bx + 18, 92, bx + 18, 120, TEAL, 3.2)
        out += rect(36, 156, 248, 46, TEAL, 10)
        out += path("M148 180l8 8 18-19", "none", PAPER, 4.0)
    else:
        # Split kiosk: scanner STILL hogs top half while manual entry squeezes into bottom strip
        out += barcode_scanner(36, 32, 248, 106, compact=True)
        for i in range(6):
            bx = 36 + i * 31
            out += rect(bx, 158, 26, 42, PAPER, 5)
            if i < 4:
                out += circle(bx + 13, 179, 3.6, INK)
            elif i == 4:
                out += line(bx + 13, 168, bx + 13, 190, TEAL, 2.4)
        out += rect(226, 158, 58, 42, TEAL, 8)
        out += path("M246 180l6 6 12-13", "none", PAPER, 3.2)
    return out


def thumbnail():
    return (
        pair(draw(0, False), draw(0, True)),
        "Choosing the quiet keypad link beneath the scanner clears the kiosk for six full-size code boxes.",
    )
