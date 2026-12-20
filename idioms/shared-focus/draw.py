from ink import *


PEOPLE = [
    ("#f5ae78", "#442638", "#0d6e66", "#ffe39a", False, False),
    ("#efb77c", "#b84926", "#c4452b", "#f8c9b0", True, False),
    ("#a7543c", "#201a35", "#2d527d", "#b4dfe0", False, True),
    ("#f3bd91", "#6c7682", "#476a52", "#c8e3c7", True, False),
]


def portrait_tile(i, x, y, w, h, tag, highlight=False):
    skin, hair, shirt, backdrop, glasses, cap = PEOPLE[i]
    cid = f"sf-{tag}-{i}"
    r = 7 if w > 60 else 5
    scale = min(w / 86.0, h / 76.0)
    cx = x + w / 2
    cy = y + h * 0.56
    face = rect(x, y, w, h, backdrop, r)
    body = path("M-32 36Q-30 12 0 12Q30 12 32 36Z", shirt)
    body += rect(-7, 2, 14, 16, skin, 6)
    body += rect(-16, -24, 32, 37, skin, 15)
    if cap:
        body += path("M-19 -11Q-18 -31 0 -30Q18 -31 19 -11Z", "#1b6f6a")
        body += rect(-19, -15, 38, 6, "#45b0a7", 3)
    else:
        body += path("M-17 -5Q-21 -29 0 -28Q21 -29 17 -5Q9 -8 5 -16Q-1 -9 -17 -5Z", hair)
    for ex in (-6, 6):
        body += circle(ex, -4, 1.9, "#24192b")
        if glasses:
            body += circle(ex, -4, 5.5, "none", "#2f3840", 1.7)
    if glasses:
        body += line(-0.5, -4, 0.5, -4, "#2f3840", 1.7)
    body += path("M-4 5Q0 9.5 4 5", stroke="#75332b", sw=1.8)
    clipped = (
        f'<defs><clipPath id="{cid}">{rect(x, y, w, h, "white", r)}</clipPath></defs>'
        f'<g clip-path="url(#{cid})">{face}'
        f'{group(body, f"translate({cx:.1f} {cy:.1f}) scale({scale:.3f})")}</g>'
    )
    stroke = GOLD if highlight else "#2e3d47"
    sw = 3.5 if highlight else 1.5
    return clipped + rect(x, y, w, h, "none", r, stroke, sw)


def card(x, y, w, h, suit_color, pip, angle=0, glow=False):
    c = ""
    if glow:
        c += rect(-w / 2 - 3, -h / 2 - 3, w + 6, h + 6, "none", 7, GOLD, 2.8)
    c += rect(-w / 2 + 1.5, -h / 2 + 2.5, w, h, "#0a211a", 5)
    c += rect(-w / 2, -h / 2, w, h, PAPER, 5, "#d8cfb8", 1)
    if pip == "heart":
        c += path("M0 7C-10 0 -10 -8 -4.5 -8C-1.5 -8 0 -5.5 0 -4C0 -5.5 1.5 -8 4.5 -8C10 -8 10 0 0 7Z", suit_color)
    elif pip == "diamond":
        c += path("M0 -9L7.5 0L0 9L-7.5 0Z", suit_color)
    else:
        c += path("M0 -9C6 -2 9 2 4.5 5.5C2 7.5 0 5.5 0 4C0 5.5 -2 7.5 -4.5 5.5C-9 2 -6 -2 0 -9Z", suit_color)
        c += path("M-3.5 9L0 3L3.5 9Z", suit_color)
    return group(c, f"translate({x} {y}) rotate({angle})")


def video_call(active, tag):
    out = bg("#161e24")
    if not active:
        positions = [(14, 14), (164, 14), (14, 108), (164, 108)]
        for i, (px, py) in enumerate(positions):
            out += portrait_tile(i, px, py, 142, 86, tag, highlight=False)
    else:
        out += portrait_tile(1, 14, 14, 214, 180, tag, highlight=True)
        # Speaking waveform indicator inside active speaker corner
        out += rect(24, 168, 42, 18, "#161e24", 9)
        for bx, bh in ((34, 6), (40, 11), (46, 8), (52, 12), (58, 5)):
            out += line(bx, 177 - bh / 2, bx, 177 + bh / 2, GOLD, 2.2)
        for slot, idx in enumerate((0, 2, 3)):
            out += portrait_tile(idx, 236, 14 + slot * 62, 70, 56, tag, highlight=False)
    # Quiet video-call bottom control strip
    out += rect(102, 206, 116, 24, "#24313b", 12)
    out += circle(126, 218, 7, "#3a4c59")
    out += circle(160, 218, 7, "#3a4c59")
    out += circle(194, 218, 7, RUST)
    return out


def card_table(active, tag):
    out = bg("#0f2e25")
    out += rect(10, 10, 300, 220, "#174739", 18, "#2c6855", 2)
    out += '<ellipse cx="160" cy="118" rx="116" ry="74" fill="#1e5947" stroke="#c7a55b" stroke-opacity=".35" stroke-width="1.5"/>'
    # Four small rim portraits around the felt
    rim = [(20, 20, 0), (138, 16, 1), (256, 20, 2), (20, 182, 3)]
    for px, py, idx in rim:
        out += portrait_tile(idx, px, py, 44, 34, tag, highlight=(active and idx == 1))
    # Played cards on center felt
    out += card(134, 118, 34, 48, INK, "spade", -12)
    out += card(162, 122, 34, 48, RUST, "diamond", 8)
    if active:
        out += card(178, 98, 38, 54, RUST, "heart", -3, glow=True)
    # Player's fanned hand at bottom center
    hand = [
        (118, 204, -12, INK, "spade"),
        (140, 199, -6, RUST, "heart"),
        (162, 197, 0, INK, "spade"),
        (184, 199, 6, RUST, "diamond"),
        (206, 204, 12, RUST, "heart"),
    ]
    for hx, hy, ang, col, pip in hand:
        out += card(hx, hy, 32, 44, col, pip, ang)
    return out


def draw(side, changed, tag=None):
    t = tag or f"s{side}c{int(changed)}"
    return card_table(changed, t) if side else video_call(changed, t)


def thumbnail():
    return (
        pair(draw(0, True, "th0"), draw(1, True, "th1")),
        "In the video call, one speaker fills almost the entire frame. Around the card table, the cards hold the center while four small portraits stay on the rim.",
    )
