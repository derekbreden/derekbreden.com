from ink import *


def draw(side, changed):
    red = "#ba352d"
    if not side:
        out = bg("#f2ead4")
        out += path("M-5 130Q88 142 133 83T328 44", stroke="#bbdbe0", sw=23)
        out += path("M43 250V160L152 51H275M124 253V161L226 59V-4M110 0V96L215 201H326",
                    stroke="#9a9e98", sw=9)
        out += path("M-10 196H76L179 93H323", stroke=red, sw=10)
        for x, y in [(43,196),(110,162),(144,128),(192,93),(262,93)]:
            out += circle(x, y, 8, PAPER, INK, 3)
        return (out + rect(6,10,190,56,PAPER,27)
                + circle(34, 38, 21, red) + text(34,46,"4",25,"white",700,"middle")
                + text(67,45,"River tram",24,INK,700) + text(185,132,"Market",16)
                + text(48,226,"Library",15))
    out = bg("#d8e1e0") + rect(12,18,296,204,"#fffdf6",8)
    out += rect(12,18,296,48,INK,8) + text(29,50,"Departures",24,PAPER,700)
    out += rect(251,25,33,29,PAPER,6) + rect(255,29,25,11,INK,3)
    out += circle(259,47,3,INK) + circle(276,47,3,INK)
    out += path("M259 54l-5 6M276 54l5 6",stroke=PAPER,sw=3)
    for i, (number, stop, time) in enumerate([("2","Quay","8:02"),("4","Market","8:06"),("7","East","8:10")]):
        y = 100+i*50
        late = i == 1 and not changed
        out += circle(40,y-8,16,red if late else INK)
        out += text(40,y-1,number,20,PAPER,700,"middle") + text(66,y,stop,20)
        out += circle(183,y-8,14,"none",red if late else MUTED,2.8)
        minutes = 18 if late else int(time[-2:])
        for angle, length in ((240 + minutes/2, 7), (minutes*6, 10)):
            hand = line(183,y-8,183,y-8-length,red if late else MUTED,2.6)
            out += group(hand,f"rotate({angle} 183 {y-8})")
        if late:
            out += path(f"M154 {y-22}v15",stroke=red,sw=4)
            out += circle(154,y,2.7,red)
        out += text(289,y,"8:18" if late else time,23,red if late else INK,700,"end",MONO)
        if i < 2:
            out += line(28,y+15,291,y+15,"#ced3ce",1)
    return out
