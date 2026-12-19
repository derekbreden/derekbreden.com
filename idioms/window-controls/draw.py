from ink import *
from window_art import cursor, frame, poppies


def strips(symbols):
    out = bg("#c6d6e6" if symbols else "#b7d9cf")
    for hover in (False, True):
        strip = frame(10, 0, 300, 95, "#253d54" if symbols else "#f7fbfa", 4 if symbols else 13)
        strip += f'<use href="#flowers" x="{29 if symbols else 221}" y="29"/>'
        if symbols:
            minimize = 139
            if hover:
                strip += rect(107, 16, 64, 63, "#527a9c", 4)
            strip += path("M123 47h32M192 33h28v28h-28ZM259 33l28 28m0-28-28 28", stroke=PAPER, sw=5)
        else:
            minimize = 113
            for x, fill, edge in ((49,"#ff6258","#dd463b"), (113,"#ffca3b","#d39724"), (177,"#42ca65","#36a24c")):
                strip += circle(x, 47, 24, fill, edge, 2)
            if hover:
                strip += path("M40 38l18 18m0-18-18 18M100 47h26", stroke="#643716", sw=5)
                strip += path("M164 34h20l-20 20ZM190 60h-20l20-20Z", "#174421")
        if hover:
            strip += group(cursor(0, 0), f"translate({minimize+3} 56) scale(1.7)")
        out += group(strip, f"translate(0 {14 + hover*115})")
    return out


def thumbnail():
    photo = '<defs><g id="flowers">' + group(poppies(), "scale(.255)") + '</g></defs>'
    return (photo + strips(False) + group(strips(True), "translate(320 0)"),
            "Pointing at the middle yellow light reveals a dash. In the other window the dash "
            "is always visible on the leftmost of the three buttons at the right.")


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
