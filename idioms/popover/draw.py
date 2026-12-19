from ink import *


def draw(side, changed):
    if side:
        out = bg("#e9ddbd")
        out += path("M-10 158L340 0M111-40L269 273M-10 45L319 232M38 263L328 62",stroke="white",sw=15)
        out += path("M-10 168H168L234 102H340",stroke=TEAL,sw=9)
        for x,y in [(168,168),(229,107)]:
            out += circle(x,y,10,"white",INK,4)
        if changed:
            out += rect(43,34,228,100,INK,11) + path("M152 133h32l-16 22Z",INK)
            out += text(63,72,"Quarry Road",20,PAPER,700) + text(63,111,"8:20    8:35",22,GOLD,700,font=MONO)
        return out
    out = bg("#213135")
    for i in range(40):
        h = (i*i+7*i)%45+8
        out += line(23+i*7,84-h,23+i*7,84+h,"#56958d",3)
    out += rect(0,170,320,70,"#101d24") + text(25,213,"Speakers",23,PAPER,700)
    out += path("M149 209l10-10 10 10",stroke=PAPER,sw=3)
    if changed:
        out += rect(23,33,274,116,PAPER,10) + path("M143 147h32l-16 20Z",PAPER)
        out += text(45,74,"Volume",19,INK,700) + text(274,74,"60%",18,TEAL,700,"end")
        out += line(50,111,270,111,"#c5cecc",7) + line(50,111,182,111,TEAL,7) + circle(182,111,12,TEAL)
    return out
