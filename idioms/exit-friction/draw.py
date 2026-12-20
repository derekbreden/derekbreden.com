from ink import *
from window_art import frame, label


def tap_ring(x, y):
    return (
        circle(x, y, 22, "none", GOLD, 2.5)
        + circle(x, y, 13, "none", RUST, 3.2)
        + circle(x, y, 4.5, RUST)
    )


def mini_card(x, y, w, h, suit_color, pip, angle=0):
    c = rect(-w / 2 + 1, -h / 2 + 2, w, h, "#0b221a", 4)
    c += rect(-w / 2, -h / 2, w, h, PAPER, 4, "#d8cfb8", 1)
    if pip == "heart":
        c += path("M0 6C-8 0 -8 -6.5 -3.5 -6.5C-1 -6.5 0 -4.5 0 -3.5C0 -4.5 1 -6.5 3.5 -6.5C8 -6.5 8 0 0 6Z", suit_color)
    elif pip == "diamond":
        c += path("M0 -7L6 0L0 7L-6 0Z", suit_color)
    else:
        c += path("M0 -7C5 -1.5 7 2 3.5 4.5C1.5 6 0 4.5 0 3.2C0 4.5 -1.5 6 -3.5 4.5C-7 2 -5 -1.5 0 -7Z", suit_color)
        c += path("M-3 7L0 2.5L3 7Z", suit_color)
    return group(c, f"translate({x} {y}) rotate({angle})")


def note_reader(tapped):
    out = bg("#c4d5d5")
    out += frame(16, 12, 288, 216, PAPER, 10)
    out += rect(16, 12, 288, 38, "#ecebe4", 10)
    out += rect(16, 38, 288, 12, "#ecebe4")
    out += line(16, 50, 304, 50, "#d2d4cb", 1.5)
    if not tapped:
        # Prominent one-tap Back button on top-left
        out += rect(24, 19, 76, 24, "#d6e9e7", 12, TEAL, 1.5)
        out += path("M38 25L32 31L38 37", stroke=TEAL, sw=2.6)
        out += text(45, 35.5, "Notes", 12.5, TEAL, 700)
        # Active note content
        out += rect(34, 66, 144, 14, INK, 4)
        out += rect(34, 90, 252, 46, "#e8efe9", 6)
        out += path("M48 126L86 98L124 120L164 102L204 126Z", "#7aa89e")
        out += circle(248, 106, 11, GOLD)
        for ly, lw in ((150, 244), (164, 228), (178, 250), (192, 186), (206, 210)):
            out += rect(34, ly, lw, 6.5, "#879794", 3)
    else:
        # Already kicked out to the notes list
        out += label(160, 36, "All Notes", 14.5, INK, 700)
        for row, (accent, w1, w2) in enumerate(
            [(TEAL, 122, 178), (RUST, 96, 152), (GOLD, 134, 168), ("#7b8d8a", 108, 140)]
        ):
            ry = 60 + row * 40
            out += rect(28, ry, 264, 32, "#f4f2ea", 6, "#dadcd3", 1)
            out += circle(44, ry + 16, 6, accent)
            out += rect(58, ry + 9, w1, 6.5, INK, 3)
            out += rect(58, ry + 19, w2, 4.5, "#96a3a0", 2)
        out += tap_ring(46, 31)
    return out


def card_game(tapped):
    out = bg("#dcc8b0")
    out += frame(16, 12, 288, 216, "#164437", 12)
    out += '<ellipse cx="160" cy="122" rx="112" ry="68" fill="#1e5947" stroke="#c8a55a" stroke-opacity=".35" stroke-width="1.5"/>'
    # Quiet circular pause control at top-left (no < Back bar)
    out += circle(38, 34, 13, "#103127", "#4a7f6d", 1.5)
    out += line(34.5, 28.5, 34.5, 39.5, PAPER, 2.8)
    out += line(41.5, 28.5, 41.5, 39.5, PAPER, 2.8)
    # Opponent seats arched around top of felt
    for sx, sy in ((88, 36), (160, 28), (232, 36)):
        out += rect(sx - 20, sy - 9, 40, 18, "#103127", 9, "#3e7260", 1.2)
        out += circle(sx - 10, sy, 4.5, "#c8a55a")
        out += rect(sx - 2, sy - 2.5, 16, 5, "#9bc0b3", 2.5)
    # Cards in play on center felt
    out += mini_card(142, 114, 34, 46, INK, "spade", -10)
    out += mini_card(172, 118, 34, 46, RUST, "heart", 9)
    # Player's hand along bottom
    for hx, hy, ang, col, pip in (
        (114, 198, -10, INK, "spade"),
        (138, 194, -4, RUST, "diamond"),
        (162, 193, 2, RUST, "heart"),
        (186, 195, 7, INK, "spade"),
        (210, 199, 13, RUST, "diamond"),
    ):
        out += mini_card(hx, hy, 30, 42, col, pip, ang)
    if tapped:
        # Scrim keeps the game visible and intact underneath
        out += '<rect x="16" y="12" width="288" height="216" rx="12" fill="#081612" opacity=".54"/>'
        # Calm centered pause sheet requiring a second deliberate choice
        out += frame(84, 58, 152, 128, PAPER, 10)
        out += label(160, 84, "Game paused", 14.5, INK, 700, SERIF)
        out += rect(102, 98, 116, 30, TEAL, 7)
        out += label(160, 118, "Resume", 13, PAPER, 700)
        out += rect(102, 138, 116, 28, "none", 7, "#b6bdb9", 1.5)
        out += label(160, 156.5, "Leave table", 12, MUTED, 600)
        out += tap_ring(38, 34)
    return out


def draw(side, changed):
    return card_game(changed) if side else note_reader(changed)


def thumbnail():
    return (
        pair(draw(0, True), draw(1, True)),
        "One corner tap drops the note reader straight back to the folder list. The same tap in the card game opens a pause sheet while the cards stay waiting underneath.",
    )
