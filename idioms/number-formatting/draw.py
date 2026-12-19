from ink import *


def draw(side, changed):
    if side:
        out = bg("#bd8158")
        for y in (16,75,134,193):
            out += rect(0,y,320,53,"#d7a574") + circle(15,y+24,4,"#86603e") + circle(305,y+24,4,"#86603e")
        out += rect(49,34,222,172,PAPER,3)
        out += text(72,69,"CRATE NO.",16,INK,700)
        out += rect(84,80,40,66,GOLD,5)
        out += text(160,135,"1000" if changed else "0999",62,INK,700,"middle",MONO)
        for i in range(43):
            if (i+(7 if changed else 3))%5 != 2:
                out += rect(74+i*4,154,1+i%3,33,INK)
        return out
    out = bg("#9db3b3") + rect(15,35,290,170,"#172b31",12)
    out += text(160,86,"CRATES ON HAND",17,"#c7e2df",700,"middle")
    if changed:
        out += circle(119,164,19,"#713b31",GOLD,2)
    return out + text(160,166,"1,000" if changed else "999",68,GOLD,700,"middle",MONO)


def thumbnail():
    out = rect(0, 0, 640, 120, "#9db3b3") + rect(10, 9, 620, 102, "#172b31", 12)
    out += rect(0, 120, 640, 120, "#d7a574") + rect(0, 178, 640, 5, "#bd8158")
    for x in (16, 624):
        for y in (149, 210):
            out += circle(x, y, 5, "#86603e")
    for changed, x in enumerate((148, 492)):
        if changed:
            out += circle(x-46, 83, 19, "#713b31", GOLD, 2.5)
        out += text(x, 85, "1,000" if changed else "999", 76, GOLD, 700, "middle", MONO)
        out += rect(x-112, 130, 224, 100, PAPER, 4)
        if not changed:
            out += rect(x-92, 135, 46, 65, GOLD, 5)
        out += text(x, 194, "1000" if changed else "0999", 76, INK, 700, "middle", MONO)
        for i in range(45):
            if (i+changed) % 5 != 2:
                out += rect(x-90+i*4, 206, 1+i%3, 15, INK)
    for y, color in ((60, PAPER), (180, INK)):
        out += path(f"M290 {y}h60m-20-20 20 20-20 20", stroke=color, sw=9)
    return out, ("The counter goes from 999 to 1,000, gaining a comma. "
                 "The crate labels go from 0999 to 1000, keeping four digits.")
