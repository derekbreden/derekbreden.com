from ink import *
from window_art import frame, label


def insect(bee):
    if bee:
        wing = path("M-4-8Q-48-40-69-19T-30 13Q-49 28-30 34T-1 5Z", "#c5e0df", "#3e6465", 2)
        wing += path("M-7 0L-49-13l-13 1M-28-7l-11 8m21 4-15 17",stroke="#799fa1",sw=1.4)
        legs = path("M-8-12l-20-9-8-21M-8 9l-18 24-2 12",stroke=INK,sw=4)
        wing = legs + wing
    else:
        wing = path("M-4-12Q-29-43-82-32Q-78-6-54 7Q-59 18-33 23Q-20 27-40 52Q-11 41-5 11Z", "#90bd65", "#52704d", 2)
        wing += path("M-4-12Q-29-43-82-32L-76-21Q-32-32-4-5", "#784136")
        wing += path("M-5 0L-65-19M-5 7L-54 7M-6 10L-25 21",stroke="#52794c",sw=1.6)
        for x, y in [(-44,-9),(-28,13)]:
            wing += circle(x,y,7,"#f6de97","#5a422e",1.5) + circle(x-1,y-1,3,"#45514f")
    body = path("M-7-21Q-26-42-34-38M7-21Q26-42 34-38",stroke=INK,sw=2.4)
    body += circle(0,-20,10,INK)
    if bee:
        body += path("M-11 1Q-22 25 0 40Q22 25 11 1", GOLD,INK,2)
        body += path("M-11 15h22M-9 28H9",stroke=INK,sw=6)
        body += circle(0,-3,15,INK) + circle(0,-4,10,"#ce8726")
    else:
        body += rect(-6,-17,12,44,"#ebdaa5",6,"#634534",2)
        body += circle(0,-11,9,"#e4cc92")
    return wing + group(wing,"scale(-1 1)") + body


def draw(side, changed):
    result = bg("#bad8d9" if side else "#c8ae88")
    if side:
        result += frame(15,26,290,190,"#274951")
    else:
        result += rect(12,36,296,185,"#674335",8)
    for idx in [not changed, changed]:
        active = idx == changed
        fill = PAPER if active else ("#274951" if side else "#eab366")
        x = 31+133*idx
        y = 32 if side else (22 if active else 17)
        result += rect(x,y,125,49,fill,9)
        result += group(insect(idx), f"translate({x+30} {y+18}) scale(.3)")
        result += label(x+89, y+25, ["Moths", "Bees"][idx], 19, PAPER if side and not active else INK)
        result += rect(22,y+35,276,143,fill,4)
    result += group(insect(changed),f"translate(160 {121 if side else 111})")
    result += label(160,194 if side else 184,"Bumblebee" if changed else "Luna moth",19,INK,700,SERIF)
    if not side:
        result += rect(12,194,296,32,"#9b5636",4)
        result += rect(115,200,90,19,"#edbc72",4,"#673632",1.5)
        result += rect(122,205,76,9,"#543126",2)
    return result


def thumbnail():
    return (draw(0, False) + group(draw(1, True), "translate(320 0)"),
            "A moth card and a bee on screen each sit under two tabs. The tab with the matching insect joins the card.")
