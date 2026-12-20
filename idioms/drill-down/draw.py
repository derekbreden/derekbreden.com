from ink import GOLD, INK, PAPER, RUST, TEAL, bg, circle, group, path, rect


def folder_icon(x, y, w, h, fill):
    tab_w = w * 0.44
    tab_h = h * 0.22
    d = (
        f"M{x} {y + 6}Q{x} {y} {x + 6} {y}H{x + tab_w:.1f}"
        f"L{x + tab_w + 7:.1f} {y + tab_h:.1f}H{x + w - 6}"
        f"Q{x + w} {y + tab_h:.1f} {x + w} {y + tab_h + 6:.1f}"
        f"V{y + h - 6}Q{x + w} {y + h} {x + w - 6} {y + h}"
        f"H{x + 6}Q{x} {y + h} {x} {y + h - 6}Z"
    )
    return path(d, fill, INK, 2.2)


def photo_card(x, y, w, h, peak_color):
    s = rect(x, y, w, h, "#d5e4e8", 6, INK, 2.0)
    s += circle(x + w * 0.72, y + h * 0.28, min(w, h) * 0.13, "#f7e09b")
    s += path(
        f"M{x + 2} {y + h - 2}L{x + w * 0.34:.1f} {y + h * 0.48:.1f}"
        f"L{x + w * 0.62:.1f} {y + h * 0.72:.1f}"
        f"L{x + w * 0.80:.1f} {y + h * 0.56:.1f}"
        f"L{x + w - 2} {y + h - 2}Z",
        peak_color,
    )
    s += rect(x, y, w, h, "none", 6, INK, 2.0)
    return s


def draw(side, changed):
    out = bg("#eae4d6")
    out += rect(20, 16, 280, 208, PAPER, 12, INK, 2.4)

    if side == 0:
        if not changed:
            # Three folders across the shelf
            out += folder_icon(40, 84, 68, 56, TEAL)
            out += folder_icon(126, 84, 68, 56, GOLD)
            out += folder_icon(212, 84, 68, 56, RUST)
        else:
            # Drill-down: back arrow + yellow album header + 3 large photographs
            out += path("M56 48H36M44 40l-8 8 8 8", "none", INK, 3.0)
            out += folder_icon(132, 29, 56, 38, GOLD)
            out += photo_card(34, 86, 76, 118, TEAL)
            out += photo_card(122, 86, 76, 118, RUST)
            out += photo_card(210, 86, 76, 118, INK)
    else:
        if not changed:
            # Three folders stacked down the left margin with quiet label bars
            for y, col, w in ((38, TEAL, 128), (99, GOLD, 108), (160, RUST, 118)):
                out += folder_icon(38, y, 52, 40, col)
                out += rect(108, y + 16, w, 10, "#cfd5d2", 5)
        else:
            # Desktop tree: all 3 folders stay visible; yellow expands inline
            out += folder_icon(36, 30, 48, 36, TEAL)
            out += rect(100, 44, 112, 9, "#cfd5d2", 4.5)
            out += folder_icon(36, 84, 48, 36, GOLD)
            # Tree connector branch from yellow folder to 3 smaller photos
            out += path("M60 120V146H98", "none", "#667779", 2.4)
            out += photo_card(102, 110, 56, 62, TEAL)
            out += photo_card(166, 110, 56, 62, RUST)
            out += photo_card(230, 110, 56, 62, INK)
            out += folder_icon(36, 174, 48, 36, RUST)
            out += rect(100, 188, 96, 9, "#cfd5d2", 4.5)
    return out
