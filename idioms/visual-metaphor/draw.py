from ink import bg, circle, group, line, path, rect, text, INK, PAPER

MAPS = "#edbc60"
MAIL = "#94c5be"


def map_sheet(coast):
    out = rect(0, 0, 64, 50, PAPER, 2, "#655846", 1.3)
    out += rect(4, 4, 56, 42, "#b9d694" if coast else "#edce92")
    if coast:
        out += path("M4 4h32Q25 21 14 23T4 46Z", "#349fb9")
        out += path("M6 40L29 24 56 32M32 8L49 43", stroke=PAPER, sw=4)
    else:
        out += path("M4 22L60 11M4 40L60 29M20 4L35 46M37 4L53 46", stroke=PAPER, sw=4)
    x = 41 if coast else 21
    pin = path("M0 14Q-11 2-11-4A11 11 0 0 1 11-4Q11 2 0 14Z", "#bf391f")
    return out + group(pin + circle(0, -4, 4, PAPER), f"translate({x} 22)")


def contents(maps):
    if maps:
        return map_sheet(False) + group(map_sheet(True), "translate(72 0)")
    return (rect(0, 0, 70, 49, "white", 3, "#515876", 2)
            + path("M2 47L29 22M68 47L41 22", stroke="#a29ec3")
            + path("M1 2L35 28 69 2", "#deddf3", "#515876", 2))


def archive(moved):
    out = bg("#e1e9e8") + rect(10, 11, 300, 218, "#fdfcf7", 10)
    out += text(24, 45, "Archive", 24, INK, 700)
    for i, maps in enumerate((not moved, moved)):
        y = 58 + 82*i
        out += line(22, y, 298, y, "#d4dbd8", 1.5)
        out += path(f"M23 {y+20}h18l8 8h26v34H23Z", MAPS if maps else MAIL, INK, 1.7)
        out += line(23, y+34, 75, y+34, INK, 1.7)
        out += text(85, y+49, "Maps" if maps else "Mail", 21, INK, 700)
        out += group(contents(maps), f"translate(158 {y+16})")
    return out


def drawer(moved):
    out = bg("#c1b4a3") + rect(13, 27, 294, 191, "#4d4742", 8)
    for i, maps in enumerate((moved, not moved)):
        y = 12 + 86*i
        color = MAPS if maps else MAIL
        folder = path("M27 36H293V108H27Z", color, "#685338", 2)
        folder += group(contents(maps), "translate(143 2) rotate(2 68 25)")
        folder += path("M27 44H39V21Q39 14 46 14H114L131 44H293V108H27Z", color, "#685338", 2)
        folder += text(53, 37, "Maps" if maps else "Mail", 19, INK, 700)
        folder += line(33, 50, 287, 50, PAPER, 1.3)
        out += group(folder, f"translate(0 {y})")
    out += rect(10, 178, 300, 54, "#856049", 4) + rect(104, 189, 112, 31, "#dcb668", 5)
    return out + rect(114, 196, 92, 18, "#3b352b", 3)


def draw(side, changed):
    return archive(changed) if side else drawer(changed)
