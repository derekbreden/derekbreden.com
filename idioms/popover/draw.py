from ink import bg, circle, line, path, rect, text, GOLD, INK, MONO, PAPER, TEAL


def transit(closed):
    out = bg("#e9ddbd")
    out += path("M-10 158L340 0M111-40L269 273M-10 45L319 232M38 263L328 62", stroke="white", sw=15)
    out += path("M-10 222L46 166H274L330 110", stroke=TEAL, sw=10)
    for x in (117, 203):
        out += circle(x, 166, 12, "white", INK, 5)
    if closed:
        return out
    out += rect(32, 26, 256, 98, INK, 12) + path("M96 122h42l-21 29Z", INK)
    out += rect(51, 48, 44, 48, PAPER, 8) + rect(56, 56, 34, 22, TEAL, 3)
    for x in (60, 86):
        out += circle(x, 87, 4, INK) + rect(x-4, 92, 8, 10, PAPER, 3)
    out += text(112, 67, "Quarry Road", 22, PAPER, 700)
    out += text(112, 101, "8:20", 24, GOLD, 700, font=MONO)
    return out + text(197, 101, "8:35", 24, GOLD, 700, font=MONO)


def mixer(closed):
    out = bg("#213135")
    for i in range(40):
        h = (i*i+7*i) % 45 + 13
        out += line(23+i*7, 84-h, 23+i*7, 84+h, "#56958d", 3)
    out += rect(0, 166, 320, 74, "#101d24") + rect(54, 177, 212, 52, "#345457", 9)
    out += path("M72 196h8l11-9v32l-11-9h-8Z", PAPER)
    out += path("M97 196q6 7 0 14M102 190q12 13 0 26", stroke=PAPER, sw=3)
    out += text(119, 211, "Speakers", 22, PAPER, 700)
    out += path("M232 208l9-10 9 10", stroke=PAPER, sw=3)
    if closed:
        return out
    out += rect(41, 35, 238, 106, PAPER, 12) + path("M139 139h42l-21 27Z", PAPER)
    out += text(62, 77, "Volume", 22, INK, 700) + text(258, 77, "60%", 21, TEAL, 700, "end")
    out += line(65, 108, 255, 108, "#c5cecc", 8) + line(65, 108, 179, 108, TEAL, 8)
    return out + circle(179, 108, 13, TEAL)


def draw(side, changed):
    return transit(changed) if side else mixer(changed)
