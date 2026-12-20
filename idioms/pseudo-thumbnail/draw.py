from ink import *
from window_art import frame, label


def bracket_part(x, y, scale=1.0):
    part = path(
        "M-20 -18H-4V4H20V18H-20Z",
        TEAL,
        INK,
        1.8,
    )
    part += circle(-12, -10, 2.8, PAPER)
    part += circle(11, 11, 2.8, PAPER)
    return group(part, f"translate({x} {y}) scale({scale})")


def mini_card(x, y, w, h, suit_color, pip, angle=0):
    c = rect(-w / 2 + 1.5, -h / 2 + 2.5, w, h, "#0a2219", 4.5)
    c += rect(-w / 2, -h / 2, w, h, PAPER, 4.5, "#d8cfb8", 1)
    if pip == "heart":
        c += path(
            "M0 7.5C-9.5 0 -9.5 -7.5 -4 -7.5C-1 -7.5 0 -5 0 -4"
            "C0 -5 1 -7.5 4 -7.5C9.5 -7.5 9.5 0 0 7.5Z",
            suit_color,
        )
    elif pip == "diamond":
        c += path("M0 -8.5L7 0L0 8.5L-7 0Z", suit_color)
    else:
        c += path(
            "M0 -8.5C6 -1.5 8 2.5 4 5.5C1.8 7 0 5.2 0 3.8"
            "C0 5.2 -1.8 7 -4 5.5C-8 2.5 -6 -1.5 0 -8.5Z",
            suit_color,
        )
        c += path("M-3.5 8.5L0 3L3.5 8.5Z", suit_color)
    return group(c, f"translate({x} {y}) rotate({angle})")


def dense_page(x, y, variant):
    """A literal scaled-down screenshot of a busy two-column web page (108 x 100)."""
    out = rect(x, y, 108, 100, "#ffffff", 5, "#cfd6d2", 1)
    # Tiny dark site header + nav links
    out += rect(x, y, 108, 11, "#2a3b40", 3)
    out += rect(x, y + 7, 108, 4, "#2a3b40")
    out += rect(x + 5, y + 4, 16, 3, "#e4e7e2", 1)
    for nx in (62, 74, 86, 97):
        out += rect(x + nx, y + 4.5, 7, 2, "#8da0a1", 1)
    # Tiny breadcrumb & page title & paragraph lines
    out += rect(x + 6, y + 15, 22, 2, "#b8c2be", 1)
    out += rect(x + 6, y + 20, 48, 3.5, "#4f6062", 1)
    for ly, lw in ((26, 62), (30, 56), (34, 44)):
        out += rect(x + 6, y + ly, lw, 1.8, "#c2cac6", 0.8)
    # Crowded main column (left) + sidebar (right)
    if variant == "upload":
        out += rect(x + 6, y + 40, 62, 24, "#f4f7f6", 2, "#a9b7b4", 0.8)
        out += rect(x + 26, y + 46, 22, 3, "#8fa19e", 1)
        out += rect(x + 20, y + 51, 34, 2, "#bcc6c3", 0.8)
        out += rect(x + 28, y + 56, 18, 4.5, "#6b8b87", 1.5)
        for ly in (68, 73, 78, 83):
            out += rect(x + 6, y + ly, 58, 2.5, "#d6dcd8", 1)
    else:
        for row in range(5):
            ry = y + 40 + row * 9
            out += rect(x + 6, ry, 24, 2, "#9ca8a5", 0.8)
            out += rect(x + 6, ry + 3.2, 60, 4.2, "#f3f5f4", 1, "#c4ccc8", 0.7)
            out += rect(x + 9, ry + 4.5, 18, 1.6, "#8d9b98", 0.6)
    # Dense right sidebar (identical chrome across both screens)
    out += rect(x + 73, y + 20, 29, 68, "#f5f6f2", 2, "#d8ddd9", 0.8)
    out += rect(x + 77, y + 24, 18, 2.5, "#687879", 1)
    for ry in (30, 35, 40, 45, 52, 57, 62, 67):
        out += rect(x + 77, y + ry, 21 if ry % 2 == 0 else 15, 2, "#bbc4c0", 0.8)
    out += rect(x + 77, y + 76, 21, 7, "#829d9a", 1.5)
    # Tiny footer bar
    out += rect(x, y + 92, 108, 8, "#edf0ec", 2)
    for fx in (8, 28, 48, 72):
        out += rect(x + fx, y + 95, 12, 2, "#b9c2be", 0.8)
    return out


def quote_tool(scaled):
    out = bg("#c8dad9")
    out += frame(14, 14, 292, 212, PAPER, 10)
    # Window title bar
    out += rect(14, 14, 292, 34, "#ede9df", 10)
    out += rect(14, 36, 292, 12, "#ede9df")
    out += line(14, 48, 306, 48, "#d4d2c7", 1.2)
    for dx in (28, 39, 50):
        out += circle(dx, 31, 3.2, "#babab0")
    out += label(166, 35.5, "Start a quote", 13.5, INK, 700)

    # Two choice cards
    cards = ((26, "Upload file", "upload"), (166, "Numbers", "numbers"))
    for cx, title, kind in cards:
        # Subtle card shadow
        out += f'<g opacity=".12">{rect(cx + 1, 64, 128, 146, INK, 9)}</g>'
        out += rect(cx, 60, 128, 148, "#ffffff", 9, "#cfd6d2", 1.4)
        px, py = cx + 10, 70
        if scaled:
            out += dense_page(px, py, kind)
        elif kind == "upload":
            # Low-density pseudo-thumbnail: dashed dropzone + part silhouette + up arrow
            out += rect(px, py, 108, 100, "#eff7f6", 6)
            out += (
                f'<rect x="{px + 10}" y="{py + 10}" width="88" height="80" rx="7" '
                f'fill="#ffffff" stroke="{TEAL}" stroke-width="2.2" stroke-dasharray="6 4.5"/>'
            )
            # Crisp upward upload arrow
            out += line(px + 54, py + 39, px + 54, py + 22, RUST, 2.8)
            out += path(
                f"M{px + 47} {py + 29}L{px + 54} {py + 21}L{px + 61} {py + 29}",
                stroke=RUST,
                sw=2.8,
            )
            # Clean part silhouette resting inside dropzone
            out += bracket_part(px + 54, py + 64, 0.92)
        else:
            # Low-density pseudo-thumbnail: two input bars -> highlighted total
            out += rect(px, py, 108, 100, "#fbf6ea", 6)
            # Input row 1
            out += rect(px + 12, py + 12, 84, 20, "#ffffff", 5, "#9cb0ad", 1.6)
            out += rect(px + 19, py + 19, 14, 6, "#c8d3cf", 2.5)
            out += text(px + 88, py + 26.5, "12", 12, INK, 700, "end", MONO)
            # Input row 2
            out += rect(px + 12, py + 38, 84, 20, "#ffffff", 5, "#9cb0ad", 1.6)
            out += rect(px + 19, py + 45, 18, 6, "#c8d3cf", 2.5)
            out += text(px + 88, py + 52.5, "8", 12, INK, 700, "end", MONO)
            # Downward arrow linking inputs to output
            out += path(
                f"M{px + 50} {py + 62}L{px + 54} {py + 67}L{px + 58} {py + 62}",
                stroke=MUTED,
                sw=2,
            )
            # Bold highlighted output pill
            out += rect(px + 12, py + 71, 84, 21, GOLD, 5.5, "#d8a839", 1.2)
            out += text(px + 54, py + 86, "$42", 13.5, INK, 700, "middle", MONO)
        out += label(cx + 64, 193, title, 12.5, INK, 700)
    return out


def card_table(scaled, clip_id):
    out = bg("#d8c1a2")
    out += frame(14, 14, 292, 212, "#174b3b", 12)
    inner = '<ellipse cx="148" cy="126" rx="112" ry="68" fill="#1e5c49" stroke="#d0ad5c" stroke-opacity=".35" stroke-width="1.5"/>'
    # Quiet opponent badge at top-left
    inner += rect(28, 28, 56, 20, "#10352a", 10, "#3b705e", 1.2)
    inner += circle(40, 38, 5, "#d5b162")
    inner += rect(50, 35.5, 24, 5, "#9ec2b5", 2.5)
    # Played cards on center-left felt
    inner += mini_card(82, 114, 38, 52, INK, "spade", -12)
    inner += mini_card(114, 120, 38, 52, RUST, "heart", 5)
    inner += mini_card(146, 112, 38, 52, RUST, "diamond", 14)
    # Player's hand along bottom-left
    for hx, hy, ang, col, pip in (
        (68, 212, -11, INK, "spade"),
        (98, 206, -4, RUST, "heart"),
        (128, 205, 3, RUST, "diamond"),
        (158, 209, 10, INK, "spade"),
    ):
        inner += mini_card(hx, hy, 34, 48, col, pip, ang)

    # Top-right score pad preview (102 x 114 at x=190, y=26)
    px, py, pw, ph = 190, 26, 102, 114
    inner += f'<g opacity=".32">{rect(px + 2, py + 4, pw, ph, "#081c15", 8)}</g>'
    inner += rect(px, py, pw, ph, PAPER, 8, "#d7ceb9", 1.2)

    if not scaled:
        # Clean low-density pseudo-thumbnail: columns, one rule, two live scores
        inner += text(px + 26, py + 31, "WE", 11, MUTED, 700, "middle")
        inner += text(px + 76, py + 31, "THEY", 11, MUTED, 700, "middle")
        inner += line(px + 10, py + 40, px + pw - 10, py + 40, "#7e8e8a", 1.8)
        inner += line(px + 51, py + 16, px + 51, py + ph - 14, "#cfd4cd", 1.3)
        inner += text(px + 26, py + 86, "14", 26, INK, 700, "middle")
        inner += text(px + 76, py + 86, "9", 26, INK, 700, "middle")
    else:
        # Literal scaled-down multi-round ledger: dense tiny header, borders, cramped rows
        inner += rect(px + 5, py + 5, pw - 10, ph - 10, "none", 3, "#aeb7b2", 0.9)
        inner += rect(px + 5, py + 5, pw - 10, 12, "#e8e4d7", 2)
        inner += rect(px + 18, py + 9.5, 52, 3, "#6d7b78", 1)
        inner += circle(px + pw - 11, py + 11, 2.5, "#a7b1ad")
        # Double header rule + column lines
        inner += line(px + 7, py + 25, px + pw - 7, py + 25, "#94a09c", 0.8)
        inner += line(px + 7, py + 27.5, px + pw - 7, py + 27.5, "#94a09c", 0.8)
        for cx in (px + 27, px + 51, px + 75):
            inner += line(cx, py + 19, cx, py + ph - 16, "#c5ccc8", 0.7)
        for cx in (px + 11, px + 32, px + 56, px + 80):
            inner += rect(cx, py + 20.5, 12, 2.5, "#7e8b88", 0.8)
        # Seven cramped microscopic rows with tiny crossed-out smudges
        for r in range(7):
            ry = py + 31 + r * 9.5
            inner += line(px + 7, ry + 7.5, px + pw - 7, ry + 7.5, "#d7dcd8", 0.6)
            for c, (cx, w) in enumerate(((12, 9), (33, 10), (57, 11), (81, 8))):
                col = "#73817e" if r == 6 else "#9ba6a3"
                inner += rect(px + cx, ry + 1.8, w, 3.2, col, 0.8)
                if r < 6 and c in (1, 2):
                    inner += line(px + cx - 1, ry + 5.5, px + cx + w + 1, ry + 1, "#7b8885", 0.7)
        # Tiny dense footer bar
        inner += rect(px + 10, py + ph - 12, 42, 2.2, "#aab4b0", 0.8)
        inner += rect(px + 64, py + ph - 13, 24, 4.5, "#b7c2be", 1.2)

    clip = f'<defs><clipPath id="{clip_id}">{rect(14, 14, 292, 212, "none", 12)}</clipPath></defs>'
    return out + clip + f'<g clip-path="url(#{clip_id})">{inner}</g>'


def draw(side, changed):
    return card_table(changed, f"pt-felt-{int(changed)}") if side else quote_tool(changed)


def thumbnail():
    return (
        pair(quote_tool(True), quote_tool(False)),
        "Two quote choices shown as dense scaled-down pages on the left, and redrawn as a crisp dashed upload box and input-to-total sketch on the right.",
    )
