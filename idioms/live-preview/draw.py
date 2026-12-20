from ink import GOLD, INK, PAPER, RUST, TEAL, bg, circle, line, path, rect
from window_art import cursor


def draw(side, changed):
    out = bg("#eae4d6")
    wall = TEAL if (side == 0 and changed) else GOLD

    # Room viewport: 260 x 134 at (30, 16)
    out += rect(30, 16, 260, 110, wall, 0)
    out += rect(30, 126, 260, 24, "#cbb799", 0)
    out += line(30, 126, 290, 126, INK, 2.0)

    # Framed mountain print on the wall
    out += rect(116, 28, 88, 52, PAPER, 4, INK, 2.2)
    out += rect(123, 35, 74, 38, "#d7e3e0", 2)
    out += path("M123 73L146 47L164 64L177 52L197 73Z", "#526464")
    out += circle(181, 44, 5.5, RUST)

    # Sofa silhouette (invariant across both sides and states)
    out += rect(86, 86, 148, 36, PAPER, 10, INK, 2.4)
    out += rect(74, 98, 22, 30, PAPER, 7, INK, 2.4)
    out += rect(224, 98, 22, 30, PAPER, 7, INK, 2.4)
    out += line(96, 114, 224, 114, "#b8c0bd", 2.0)
    out += line(88, 128, 88, 138, INK, 3.4)
    out += line(232, 128, 232, 138, INK, 3.4)

    # Crisp outer room frame
    out += rect(30, 16, 260, 134, "none", 8, INK, 2.4)

    # Three color swatches + confirm button along y=194
    swatches = ((60, GOLD), (122, RUST), (184, TEAL))
    selected_idx = 2 if changed else 0
    for idx, (cx, col) in enumerate(swatches):
        if idx == selected_idx:
            out += circle(cx, 194, 24, "none", INK, 3.0)
            out += circle(cx, 194, 20.5, "none", PAPER, 2.6)
        out += circle(cx, 194, 18.5, col, INK, 2.0)

    # Confirm check button
    out += rect(232, 174, 58, 40, INK, 9)
    out += path("M251 195l7 7 14-15", "none", PAPER, 3.6)

    # Pointer on the active swatch
    px = swatches[selected_idx][0] + 6
    out += cursor(px, 198)
    return out
