from ink import *


def album():
    out = rect(-64, -64, 128, 128, "#fc887a", 3) + circle(0, -13, 40, "#ffe58c")
    for y, fill in ((-9, "#ba526b"), (8, "#743968"), (24, "#42285a"), (40, "#281b47")):
        out += path(f"M-64 {y}q26-12 64 0t64 0V64H-64Z", fill)
    return out + path("M-34-26l10 4 8-7M8-15l6 3 7-6", stroke="#4c2353", sw=2.5)


def blurred_cover():
    out = """<defs>
      <linearGradient id="hills" x1="0" y1="0" x2="0" y2="1">
        <stop stop-color="#fc8476"/><stop offset=".4" stop-color="#fda472"/>
        <stop offset=".62" stop-color="#974565"/><stop offset=".84" stop-color="#502963"/>
        <stop offset="1" stop-color="#281b47"/>
      </linearGradient>
      <radialGradient id="glow">
        <stop stop-color="#ffe58c"/><stop offset="1" stop-color="#ffe58c" stop-opacity="0"/>
      </radialGradient>
    </defs>"""
    return out + rect(-64, -64, 128, 128, "url(#hills)", 3) + circle(0, -16, 48, "url(#glow)")


def spinner():
    out = circle(0, 0, 17, "#291d34")
    out += circle(0, 0, 10, "none", "#6e596f", 4)
    return out + path("M0 -10A10 10 0 0 1 6 8", stroke=PAPER, sw=4)


def draw(side, changed):
    if not side:
        out = bg("#211b30")
        out += group(album() if changed else blurred_cover(), "translate(160 95) scale(1.23)")
        if not changed:
            out += group(spinner(), "translate(160 95) scale(1.2)")
        out += path("M150 190V222L177 206Z", PAPER)
        return out + path("M123 196V216L106 206ZM197 196V216L214 206Z", "#d4c5eb") + path(
            "M105 196V216M215 196V216", stroke="#d4c5eb", sw=4)
    out = bg("#fcf4ef")
    samples = ((6, 12, 16, 9, 5, 7, 14, 10, 7, 5, 10, 12, 7, 10, 18, 8, 10, 5, 5),
               (4, 8, 11, 17, 6, 10, 13, 7, 6, 13, 17, 8, 7, 10, 6),
               (5, 7, 6, 15, 10, 17, 10, 8, 4, 7, 13, 6, 8, 14, 11, 10, 5))
    for i, heights in enumerate(samples):
        y = 44 + i * 76
        if i:
            out += line(19, y - 38, 301, y - 38, "#d6c6be", 1)
        if changed:
            out += group(album(), f"translate(44 {y}) scale(.44)")
            for x, height in enumerate(heights):
                out += line(95 + x * 8, y - height, 95 + x * 8, y + height, "#743968", 5)
            out += circle(280, y, 17, "#291d34")
            out += path(f"M275 {y-8}v16l13-8Z", PAPER)
        else:
            out += rect(16, y - 28, 56, 56, "#d8ccd1", 4)
            out += rect(92, y - 16, len(heights)*8, 32, "#d8ccd1", 6)
            out += group(spinner(), f"translate(280 {y})")
    return out


def thumbnail():
    def player(loaded):
        art = album() if loaded else blurred_cover() + spinner()
        return (bg("#211b30") + group(art, "translate(160 85) scale(1.15)") +
                f'<svg y="168" width="320" height="72" viewBox="0 7 320 72">{draw(1, loaded)}</svg>')

    return (pair(player(False), player(True)),
            "A blurred sunset sharpens into an album cover. A gray square and bar become a small cover and waveform.")
