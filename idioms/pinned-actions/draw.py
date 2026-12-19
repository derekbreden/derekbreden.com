from ink import bg, circle, group, line, path, rect, text, INK, PAPER, MONO, SERIF

SONGS = ("Half a Mile", "Mint Tea", "Top Floor", "Ebb Tide", "Meadow", "Rain Delay", "Bluest Sky", "Slow Moon")


def draw(side, changed):
    first = 4 * changed
    if side:
        s = bg("#793528") + rect(11, 11, 298, 157, INK, 10)
        for i, title in enumerate(SONGS[first:first+4]):
            x, y = 22 + i%2 * 142, 20 + (i//2)*72
            s += rect(x, y, 134, 66, PAPER, 3)
            s += rect(x+4, y+4, 126, 58, "none", 1, "#bf6a4c")
            s += rect(x+46, y+2, 42, 21, "#b7442b", 2)
            s += text(x+67, y+18, f"A{first+1+i}", 16, "white", 700, "middle", MONO)
            s += text(x+67, y+47, title, 17, INK, 700, "middle", SERIF)
        s += rect(0, 177, 320, 63, "#c9c2ae") + rect(0, 177, 320, 4, "#f2eee0")
        for x in [16, 304]:
            s += circle(x, 209, 6, "#948e82") + line(x-2, 211, x+2, 207)
        for i, word in enumerate(("BACK", "NEXT")):
            x = 37+i*131
            s += rect(x, 190, 115, 43, "#6f6a5b", 7) + rect(x, 187, 115, 39, "#fff6d8", 7, INK)
            s += text(x+57, 214, word, 20, INK, 700, "middle", MONO)
        return s
    s = bg("#202034")
    for i, title in enumerate(SONGS[first:first+4]):
        y = 33 + i*42
        s += text(19, y, f"0{first+i+1}", 17, "#c6c1e2", 400, font=MONO)
        s += text(63, y, title, 21, PAPER, 700)
        s += line(20, y+12, 288, y+12, "#49495f", 1)
    s += rect(300, 14 + changed*79, 6, 67, "#9d9cba", 3)
    s += rect(0, 175, 320, 65, "#403d5f")
    s += circle(160, 207, 25, "#8de0c6") + rect(151, 197, 6, 20, INK, 1) + rect(163, 197, 6, 20, INK, 1)
    skip = path("M-10 -10 L6 0 -10 10 Z M6 -10 h4 v20 h-4 Z", PAPER)
    return s + group(skip, "translate(229 207)") + group(skip, "translate(91 207) scale(-1 1)")
