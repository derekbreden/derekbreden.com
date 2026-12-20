from ink import *
from window_art import frame, label


def mini_card(x, y, w, h, suit_color, pip, angle=0):
    c = rect(-w / 2 + 1.5, -h / 2 + 2.5, w, h, "#092119", 4)
    c += rect(-w / 2, -h / 2, w, h, PAPER, 4, "#d8cfb8", 1)
    if pip == "heart":
        c += path(
            "M0 6.5C-8.5 0 -8.5 -6.5 -3.5 -6.5C-1 -6.5 0 -4.5 0 -3.5"
            "C0 -4.5 1 -6.5 3.5 -6.5C8.5 -6.5 8.5 0 0 6.5Z",
            suit_color,
        )
    elif pip == "diamond":
        c += path("M0 -7.5L6.2 0L0 7.5L-6.2 0Z", suit_color)
    else:
        c += path(
            "M0 -7.5C5.2 -1.5 7 2 3.5 4.8C1.5 6.2 0 4.5 0 3.2"
            "C0 4.5 -1.5 6.2 -3.5 4.8C-7 2 -5.2 -1.5 0 -7.5Z",
            suit_color,
        )
        c += path("M-3 7.5L0 2.5L3 7.5Z", suit_color)
    return group(c, f"translate({x} {y}) rotate({angle})")


def route_map(pulled, clip_id):
    out = bg("#c5d4db")
    # Upright phone casing with soft shadow
    out += frame(76, 10, 168, 220, "#23363c", 20)
    # Screen viewport: x=84..236 (152w), y=18..222 (204h)
    sx, sy, sw, sh = 84, 18, 152, 204
    screen = rect(sx, sy, sw, sh, "#edf2e4")
    # Green park areas + warm town blocks
    screen += path(
        f"M{sx} {sy + 26}Q{sx + 48} {sy + 14} {sx + 78} {sy + 48}"
        f"T{sx + 106} {sy + 108}L{sx} {sy + 124}Z",
        "#c8ddb0",
    )
    screen += path(
        f"M{sx + 98} {sy}C{sx + 92} {sy + 42} {sx + 128} {sy + 68} {sx + 152} {sy + 74}"
        f"V{sy}Z",
        "#7dbcc4",
    )
    screen += path(
        f"M{sx} {sy + 132}Q{sx + 56} {sy + 122} {sx + 112} {sy + 144}"
        f"T{sx + 152} {sy + 140}V{sy + sh}H{sx}Z",
        "#f5edd7",
    )
    # Crisp white streets
    screen += path(
        f"M{sx} {sy + 76}L{sx + 152} {sy + 62}"
        f"M{sx + 42} {sy}L{sx + 54} {sy + 204}"
        f"M{sx + 96} {sy + 46}L{sx + 112} {sy + 204}"
        f"M{sx} {sy + 136}L{sx + 152} {sy + 122}",
        stroke="#ffffff",
        sw=5,
    )
    # Highlighted route polyline from lower-left up to Harbor pin
    route_d = f"M{sx + 38} {sy + 132}L{sx + 50} {sy + 129}L{sx + 47} {sy + 72}L{sx + 102} {sy + 66}L{sx + 100} {sy + 42}"
    screen += path(route_d, stroke=PAPER, sw=7)
    screen += path(route_d, stroke=TEAL, sw=3.8)
    # Start dot
    screen += circle(sx + 38, sy + 132, 5.5, TEAL, PAPER, 2)
    # Harbor destination pin (stays visible above pulled sheet!)
    px, py = sx + 100, sy + 42
    screen += path(
        f"M{px} {py}C{px - 9} {py - 10} {px - 10} {py - 22} {px} {py - 22}"
        f"C{px + 10} {py - 22} {px + 9} {py - 10} {px} {py}Z",
        RUST,
        PAPER,
        1.8,
    )
    screen += circle(px, py - 14, 3.2, PAPER)
    screen += rect(sx + 14, sy + 20, 62, 20, PAPER, 5, "#cfd6cc", 1)
    screen += text(sx + 45, sy + 33.5, "Harbor", 10.5, INK, 700, "middle")

    # Bottom sheet (slides up from y=176 to y=92)
    sheet_y = 92 if pulled else 176
    screen += f'<g opacity=".06">{rect(sx, sheet_y - 4, sw, 144, "#102124", 14)}</g>'
    screen += f'<g opacity=".14">{rect(sx, sheet_y - 2, sw, 142, "#102124", 14)}</g>'
    screen += rect(sx, sheet_y, sw, 142, PAPER, 14, "#d3d6cd", 1)
    # Drag handle pill
    screen += rect(sx + 58, sheet_y + 8, 36, 4.2, "#b5bfbc", 2.1)
    # Sheet header (always visible even when peeking!)
    screen += text(sx + 13, sheet_y + 31, "Harbor Ferry", 12, INK, 700)
    screen += text(sx + sw - 13, sheet_y + 31, "12 min", 11, TEAL, 700, "end")
    screen += line(sx + 12, sheet_y + 42, sx + sw - 12, sheet_y + 42, "#e1e3db", 1.2)
    # Route step rows (tucked just below the bezel when resting; all 3 visible when pulled!)
    steps = (
        (TEAL, "Oak St", "0.4 mi"),
        (TEAL, "Pier Rd", "0.3 mi"),
        (RUST, "Ferry Dock", "7:15"),
    )
    for i, (dot, road, dist) in enumerate(steps):
        ry = sheet_y + 62 + i * 26
        screen += circle(sx + 20, ry - 4, 5, dot)
        screen += circle(sx + 20, ry - 4, 2, PAPER)
        screen += text(sx + 32, ry, road, 11, INK, 600)
        screen += text(sx + sw - 13, ry, dist, 10, MUTED, 600, "end", MONO)
        if i < 2:
            screen += line(sx + 20, ry + 3, sx + 20, ry + 16, "#c9d2ce", 1.6)

    clip = f'<defs><clipPath id="{clip_id}">{rect(sx, sy, sw, sh, "none", 13)}</clipPath></defs>'
    # Subtle speaker notch at top bezel
    bezel_detail = rect(144, 13, 32, 3, "#3c535a", 1.5)
    return out + clip + f'<g clip-path="url(#{clip_id})">{screen}</g>' + bezel_detail


def score_pad(x, y):
    """Cream ruled paper score pad (128 x 154) with crossed-out rounds and live totals."""
    w, h = 128, 154
    pad = f'<g opacity=".28">{rect(x - 4, y + 4, w + 4, h, "#071a13", 9)}</g>'
    pad += rect(x, y, w, h, PAPER, 8, "#d6cdb8", 1.2)
    # Column headers
    pad += text(x + 32, y + 25, "WE", 11, MUTED, 700, "middle")
    pad += text(x + 96, y + 25, "THEY", 11, MUTED, 700, "middle")
    # Single header rule & clean center column rule
    pad += line(x + 10, y + 34, x + w - 10, y + 34, "#7f8f8b", 1.8)
    pad += line(x + 64, y + 14, x + 64, y + h - 14, "#ced4cd", 1.3)
    # Previous rounds (quiet muted ink + crisp diagonal pencil strikethrough)
    for dy, left_v, right_v in ((64, "4", "2"), (96, "9", "6")):
        ry = y + dy
        pad += text(x + 32, ry, left_v, 16, "#8d9895", 600, "middle")
        pad += line(x + 21, ry + 2, x + 43, ry - 13, "#9da7a3", 1.7)
        pad += text(x + 96, ry, right_v, 16, "#8d9895", 600, "middle")
        pad += line(x + 85, ry + 2, x + 107, ry - 13, "#9da7a3", 1.7)
    # Current live scores (bold dark ink, no strikethrough)
    pad += text(x + 32, y + 134, "14", 22, INK, 700, "middle")
    pad += text(x + 96, y + 134, "9", 22, INK, 700, "middle")
    return pad


def card_table(pulled, clip_id):
    out = bg("#dec7ac")
    out += frame(14, 16, 292, 208, "#26211c", 13)
    tx, ty, tw, th = 19, 21, 282, 198
    felt = rect(tx, ty, tw, th, "#174b3b")
    felt += '<ellipse cx="144" cy="120" rx="108" ry="64" fill="#1e5c49" stroke="#d0ad5c" stroke-opacity=".35" stroke-width="1.5"/>'
    # Opponent seats along top-left & top-center
    for sx, sy in ((64, 38), (138, 34)):
        felt += rect(sx - 24, sy - 9, 48, 18, "#103429", 9, "#3d705f", 1.2)
        felt += circle(sx - 13, sy, 4.5, "#d4b060")
        felt += rect(sx - 4, sy - 2.5, 20, 5, "#9ec1b5", 2.5)
    # Played cards overlapping cleanly on center-left felt
    felt += mini_card(74, 114, 34, 48, INK, "spade", -12)
    felt += mini_card(102, 119, 34, 48, RUST, "heart", 4)
    felt += mini_card(128, 112, 34, 48, RUST, "diamond", 13)
    # Player's hand cards peeking along bottom-left
    for hx, hy, ang, col, pip in (
        (56, 208, -11, INK, "spade"),
        (84, 203, -4, RUST, "heart"),
        (112, 202, 3, RUST, "diamond"),
        (140, 206, 10, INK, "spade"),
    ):
        felt += mini_card(hx, hy, 32, 44, col, pip, ang)

    # Same score pad: resting at the right edge (x=232, 69px peeking in) vs pulled onto the felt (x=162)
    pad_x = 162 if pulled else 232
    felt += score_pad(pad_x, 42)

    clip = f'<defs><clipPath id="{clip_id}">{rect(tx, ty, tw, th, "none", 9)}</clipPath></defs>'
    return out + clip + f'<g clip-path="url(#{clip_id})">{felt}</g>'


def draw(side, changed):
    if side:
        return card_table(changed, f"pe-table-{int(changed)}")
    return route_map(changed, f"pe-phone-{int(changed)}")
