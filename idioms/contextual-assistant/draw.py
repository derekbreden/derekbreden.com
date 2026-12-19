from ink import bg, circle, group, line, path, rect, text, INK, GOLD, PAPER, TEAL, SERIF


def painting(changed):
    if changed:
        s = rect(0, 0, 100, 100, "#eee0be")
        s += path("M49 98 Q52 68 38 33 M49 92 Q28 90 16 62 Q41 65 49 92 M50 73 Q50 59 75 45 Q81 64 50 73", TEAL, TEAL, 4)
        for angle in range(0, 360, 45):
            s += group(circle(41, 16, 11, "#bd4338"), f"rotate({angle} 41 33)")
        return s + circle(41, 33, 13, "#502429") + circle(41, 33, 7, GOLD)
    s = rect(0, 0, 100, 100, "#5797b6") + circle(62, 38, 21, GOLD)
    s += path("M0 51 L31 24 70 63 100 42 V100 H0 Z", "#234060")
    s += path("M0 61 Q28 52 61 68 T100 65 V100 H0 Z", "#7dd3c4")
    return s + path("M0 87 Q29 64 57 80 T100 76 V100 H0 Z", TEAL)


def draw(side, changed):
    if side:
        title, artist = ("Bloom", "Val West") if changed else ("Drift", "Ida Moss")
        s = bg("#1f273a") + group(painting(changed), "translate(20 17)")
        s += text(141, 39, "NOW PLAYING", 15, "#c2cddd", 700)
        s += text(141, 73, title, 28, "white", 700)
        s += line(142, 97, 292, 97, "#7b8ba5", 4) + line(142, 97, 202, 97, "#7dd3c4", 4)
        s += circle(202, 97, 6, PAPER)
        answer, fill = f"{title} by {artist}.", "#a4e4d8"
    else:
        number = 7+changed
        s = bg("#eddfc3")
        s += rect(21, 10, 116, 116, "#8c6b42", 1) + rect(25, 14, 108, 108, PAPER)
        s += group(painting(changed), "translate(29 18)")
        s += rect(147, 86, 34, 34, PAPER) + text(164, 110, number, 20, INK, 700, "middle")
        s += rect(193, 13, 104, 110, "#303c3d", 13)
        s += text(245, 38, "GUIDE", 15, PAPER, 700, "middle")
        s += rect(205, 47, 80, 37, "#b5dac1", 3)
        s += text(245, 75, number, 28, INK, 700, "middle")
        for i in range(4):
            s += circle(219+17*i, 103, 5, "#94a6a1")
        artist = "Leo Bell" if changed else "Emmy Park"
        answer, fill = f"No. {number} by {artist}.", "white"
    s += rect(97, 133, 205, 40, TEAL, 15) + path("M288 168 l15 8 -4 -17 Z", TEAL)
    s += text(199, 160, "Who made this?", 21, PAPER, 700, "middle")
    s += rect(18, 183, 231, 42, fill, 16) + path("M31 220 l-14 8 4 -18 Z", fill)
    return s + text(134, 211, answer, 19, INK, 700, "middle", SERIF)
