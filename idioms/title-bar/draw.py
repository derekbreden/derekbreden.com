from ink import *
from window_art import frame, label


def plan(rigging):
    ink = "#d9f6fe"
    shape = path("M0 0Q110 10 212-4L193 14Q136 23 17 16Z", "#2f7184", ink)
    shape += path("M7 5Q109 14 204 2M94 19l6 10h24l9-11M16 16l4 10h8l-1-9", stroke=ink, sw=1.4)
    if rigging:
        shape += path("M105 3V-74M13 0l92-74L198-4", stroke=ink, sw=1.4)
        shape += path("M99-68L35-7H99ZM112-63Q150-44 178-11L112-7Z", "#5295a4", ink, 1.5)
        shape += path("M105-74l23 5-23 5", GOLD)
        return group(shape, "translate(54 177)")
    shape += path("M45 3l14-17h49l21 8h15l6 10M70-13l-4 16M103-13l4 16", stroke=ink)
    shape += path("M0-10v-34M212-14v-30M1-37h210M6-42l-6 5 6 5M206-42l6 5-6 5", stroke=GOLD, sw=1.5)
    shape += rect(77,-47,58,19,"#195370") + label(106,-32,"6.4 m",16,GOLD,700,MONO)
    return group(shape, "translate(54 166)")


def emblem(kind, color):
    hull = path("M-18-5Q0-1 18-6L11 6H-10Z", color)
    hull += path("M-7-4l4-5h7l4 5", stroke=color, sw=3)
    sails = path("M1-15V10H-17ZM5-10L18 10H5Z", color)
    if kind == 2:
        return group(sails, "translate(0 -4) scale(.72)") + path("M-18 6H18L11 13H-11Z", RUST)
    return sails if kind else hull


def strips(project):
    out = bg("#c5dcd7" if project else "#c6d4de")
    for active, name in enumerate(("Hull", "Rigging")):
        strip = frame(12, 0, 296, 102, "#f8f8f4")
        for x in (31, 46, 61):
            strip += circle(x, 27, 4.5, "#99adb3")
        title = emblem(2, TEAL) if project else emblem(active, "#195370")
        strip += group(title, "translate(106 29) scale(1.55)")
        strip += text(148, 37, "Sea Lark" if project else name, 27, INK, 700)
        strip += rect(12, 54, 296, 42, "#b3c8d2")
        strip += rect(12, 94, 296, 8, "#195370")
        for tab, x in enumerate((88, 232)):
            if tab == active:
                strip += rect(x-68, 58, 136, 44, "#195370", 7)
            icon = emblem(tab, PAPER if tab == active else MUTED)
            strip += group(icon, f"translate({x} {81 if tab == active else 78}) scale(1.32)")
        out += group(strip, f"translate(0 {10 + active*116})")
    return out


def thumbnail():
    return (strips(False) + group(strips(True), "translate(320 0)"),
            "The selected tab changes from a hull to sails. The first window title changes with it. "
            "The second keeps the whole boat and the name Sea Lark.")


def draw(side, changed):
    pages = ["Hull", "Rigging"]
    result = bg("#c6d4de" if not side else "#c5dcd7")
    result += frame(14,13,292,209,"#f8f8f4")
    for x in [32, 48, 64]:
        result += circle(x,33,4.4,"#a4b5b9")
    result += group(emblem(2 if side else changed, TEAL), "translate(118 34)")
    result += text(145, 41, "Sea Lark" if side else pages[changed], 21, INK, 700)
    result += rect(14,54,292,34,"#bfd1da")
    for index, page in enumerate(pages):
        active = index == changed
        x = 20+144*index
        if active:
            result += rect(x,57,136,38,"#195370",6)
        color = PAPER if active else INK
        result += group(emblem(index, color), f"translate({x+30} 73) scale(.77)")
        result += text(x+54, 79, page, 17, color, 700 if active else 400)
    result += rect(14,86,292,127,"#195370")
    for x in range(20,306,14):
        result += line(x,86,x,213,"#28647f",.8)
    for y in range(94,213,14):
        result += line(14,y,306,y,"#28647f",.8)
    return result + plan(changed)
