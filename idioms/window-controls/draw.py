from ink import *
from window_art import cursor, frame, poppies


def draw(side, changed):
    result = bg("#b7d9cf" if not side else "#c6d6e6")
    result += frame(14, 16, 292, 204, "#f7fbfa" if not side else "#253d54", 12 if not side else 4)
    result += group(poppies(), "translate(26 64)")
    if not side:
        for x, fill, border in [(40,"#ff6258","#dd463b"), (72,"#ffca3b","#d39724"), (104,"#42ca65","#36a24c")]:
            result += circle(x, 41, 11, fill, border)
        result += text(148, 48, "Poppies", 20, INK, 700)
        if changed:
            result += path("M36 37l8 8m0-8-8 8M66 41h12", stroke="#643716", sw=2.5)
            result += path("M98 35h9l-9 9ZM110 47h-9l9-9Z", "#174421")
            result += cursor(74,45)
    else:
        result += text(31, 48, "Poppies", 20, PAPER, 700)
        if changed:
            result += rect(174, 22, 40, 37, "#4a6a89", 3)
        result += path("M186 41h16M226 34h14v14h-14ZM265 34l14 14m0-14-14 14", stroke=PAPER, sw=2.5)
        if changed:
            result += cursor(196,45)
    return result
