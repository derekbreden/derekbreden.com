from ink import *
from window_art import frame


FACES = [
    ("#f5ae78", "#442638", "#0d6e66", "#ffe39a"),
    ("#efb77c", "#b84926", "#c4452b", "#f8c9b0"),
    ("#a7543c", "#201a35", "#2d527d", "#b4dfe0"),
]


def face_avatar(i, cx, cy, r, tag):
    skin, hair, shirt, base = FACES[i]
    cid = f"va-av-{tag}-{i}"
    s = r / 24.0
    art = circle(cx, cy, r, base)
    body = path("M-18 24Q-17 8 0 8Q17 8 18 24Z", shirt)
    body += rect(-4, 1, 8, 10, skin, 3.5)
    body += rect(-10, -15, 20, 23, skin, 9.5)
    body += path("M-11 -3Q-13 -18 0 -17Q13 -18 11 -3Q6 -5 3 -10Q-1 -6 -11 -3Z", hair)
    body += circle(-4, -2, 1.3, "#24192b") + circle(4, -2, 1.3, "#24192b")
    body += path("M-3 3.5Q0 6.5 3 3.5", stroke="#75332b", sw=1.3)
    return (
        f'<defs><clipPath id="{cid}">{circle(cx, cy, r, "white")}</clipPath></defs>'
        f'<g clip-path="url(#{cid})">{art}'
        f'{group(body, f"translate({cx} {cy}) scale({s:.3f})")}</g>'
        + circle(cx, cy, r, "none", PAPER, 2)
    )


def seat_well(i, x, y, w, h, joined, tag):
    if not joined:
        out = rect(x, y, w, h, "#103027", 7)
        out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="none" stroke="#8ac4b1" stroke-width="2" stroke-dasharray="5 4"/>'
        # Muted camera-off symbol centered in well
        cx, cy = x + w / 2, y + h / 2
        out += rect(cx - 12, cy - 7, 17, 14, "none", 2.8, "#9ad0be", 2.2)
        out += path(f"M{cx + 5} {cy - 3}L{cx + 13} {cy - 7}V{cy + 7}L{cx + 5} {cy + 3}Z", "none", "#9ad0be", 2.2)
        out += line(cx - 13, cy + 10, cx + 13, cy - 10, "#e6f2ec", 2.4)
        return out

    skin, hair, shirt, base = FACES[i]
    cid = f"va-well-{tag}-{i}"
    cx, cy = x + w / 2, y + h * 0.56
    s = min(w / 62.0, h / 48.0)
    body = path("M-24 24Q-22 8 0 8Q22 8 24 24Z", shirt)
    body += rect(-5, 1, 10, 12, skin, 4)
    body += rect(-12, -17, 24, 27, skin, 11)
    body += path("M-13 -3Q-15 -21 0 -20Q15 -21 13 -3Q7 -5 4 -11Q-1 -6 -13 -3Z", hair)
    body += circle(-4.5, -2.5, 1.5, "#24192b") + circle(4.5, -2.5, 1.5, "#24192b")
    body += path("M-3.5 4Q0 7.5 3.5 4", stroke="#75332b", sw=1.5)
    out = (
        f'<defs><clipPath id="{cid}">{rect(x, y, w, h, "white", 7)}</clipPath></defs>'
        f'<g clip-path="url(#{cid})">{rect(x, y, w, h, base, 7)}'
        f'{group(body, f"translate({cx:.1f} {cy:.1f}) scale({s:.3f})")}</g>'
        + rect(x, y, w, h, "none", 7, GOLD, 2)
        + circle(x + w - 7, y + 7, 3.5, "#36d399", "#103027", 1.4)
    )
    return out


def mini_card(x, y, w, h, suit_color, pip, angle=0):
    c = rect(-w / 2 + 1, -h / 2 + 2, w, h, "#0b221a", 4)
    c += rect(-w / 2, -h / 2, w, h, PAPER, 4, "#d8cfb8", 1)
    if pip == "heart":
        c += path("M0 5.5C-7.5 0 -7.5 -6 -3.2 -6C-1 -6 0 -4 0 -3C0 -4 1 -6 3.2 -6C7.5 -6 7.5 0 0 5.5Z", suit_color)
    elif pip == "diamond":
        c += path("M0 -6.5L5.5 0L0 6.5L-5.5 0Z", suit_color)
    else:
        c += path("M0 -6.5C4.5 -1 6.5 2 3.2 4.2C1.2 5.5 0 4 0 2.8C0 4 -1.2 5.5 -3.2 4.2C-6.5 2 -4.5 -1 0 -6.5Z", suit_color)
        c += path("M-2.8 6.5L0 2.2L2.8 6.5Z", suit_color)
    return group(c, f"translate({x} {y}) rotate({angle})")


def notebook(joined, tag):
    out = bg("#d5d4cc")
    out += frame(16, 12, 288, 216, PAPER, 10)
    out += rect(16, 12, 288, 42, "#eeece3", 10)
    out += rect(16, 40, 288, 14, "#eeece3")
    out += line(16, 54, 304, 54, "#d4d4ca", 1.5)
    # Page icon + document title bar
    out += rect(30, 24, 15, 18, TEAL, 3)
    out += line(34, 30, 41, 30, PAPER, 1.8) + line(34, 35, 39, 35, PAPER, 1.8)
    title_w = 96 if joined else 140
    out += rect(54, 28, title_w, 10, INK, 4)
    if joined:
        # Three collaborator avatars pop into the previously empty top-right bar
        for i, cx in enumerate((226, 252, 278)):
            out += face_avatar(i, cx, 33, 12, tag)
        out += circle(202, 33, 4, "#27a57a")
    # Document body lines
    out += rect(34, 72, 168, 12, INK, 4)
    for ly, lw in ((98, 248), (114, 232), (130, 242), (146, 186), (170, 244), (186, 214), (202, 164)):
        out += rect(34, ly, lw, 6.5, "#8b9895", 3)
    return out


def card_table(joined, tag):
    out = bg("#d9cbb6")
    out += frame(16, 12, 288, 216, "#164437", 12)
    out += '<ellipse cx="160" cy="134" rx="108" ry="62" fill="#1e5947" stroke="#c8a55a" stroke-opacity=".35" stroke-width="1.5"/>'
    # Three fixed video wells arched along the top rim — never disappear, never jump
    wells = [(28, 28, 60, 44), (130, 20, 60, 44), (232, 28, 60, 44)]
    for i, (wx, wy, ww, wh) in enumerate(wells):
        out += seat_well(i, wx, wy, ww, wh, joined, tag)
    # Played cards on center felt
    out += mini_card(142, 126, 32, 44, INK, "spade", -9)
    out += mini_card(172, 130, 32, 44, RUST, "heart", 8)
    # Player hand at bottom
    for hx, hy, ang, col, pip in (
        (114, 200, -10, INK, "spade"),
        (138, 196, -4, RUST, "diamond"),
        (162, 195, 2, RUST, "heart"),
        (186, 197, 7, INK, "spade"),
        (210, 201, 13, RUST, "diamond"),
    ):
        out += mini_card(hx, hy, 28, 40, col, pip, ang)
    return out


def draw(side, changed):
    tag = f"s{side}c{int(changed)}"
    return card_table(changed, tag) if side else notebook(changed, tag)
