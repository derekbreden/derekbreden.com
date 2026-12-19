from ink import bg, circle, line, path, rect, text, PAPER, INK, MONO, SERIF

SIGNALS = ("#ff624f", "#6bcbea")


def draw(side, changed):
    if side:
        s = bg("#24223a") + text(22, 42, "Late Shift FM", 30, PAPER, 700, font=SERIF)
        s += circle(33, 78, 10, SIGNALS[changed])
        s += text(54, 86, "Replay" if changed else "Live", 23, PAPER, 700)
        s += line(22, 111, 296, 111, "#4e4a61", 1)
        s += circle(49, 168, 28, PAPER) + path("M41 155 L62 168 41 181 Z", INK)
        heights = (7, 11, 6, 21, 35, 20, 9, 16, 27, 31, 13, 5, 6, 14, 9, 22, 32, 11, 21, 7, 16, 11, 5, 14, 8)
        for i, h in enumerate(heights):
            s += line(98+i*8, 168-h, 98+i*8, 168+h, "#b9aedc", 4)
        return s
    s = bg("#534d44") + rect(8, 9, 304, 222, "#8a857b", 10)
    s += rect(11, 9, 298, 214, "#d0cbbb", 10)
    for x in (24, 296):
        for y in (22, 208):
            s += circle(x, y, 6, "#8a857b") + line(x-3, y+2, x+3, y-2)
    s += rect(36, 32, 248, 120, "#363836", 5)
    for i, name in enumerate(("LIVE", "REPLAY")):
        y = 65+55*i
        s += circle(76, y, 21, "#121a18", "#7a7d77", 2)
        s += circle(76, y, 16, SIGNALS[i] if i == changed else "#4d504f")
        s += circle(71, y-5, 5, "#fff4bd" if i == changed else "#686967")
        s += text(117, y+10, name, 30, PAPER, 700, font=MONO)
    for i in range(17):
        x = 63+i*12
        s += rect(x, 171, 5, 29, "#605f54", 2)
    return s
