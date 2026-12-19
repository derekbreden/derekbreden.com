from ink import *


def draw(side, changed):
    if not side:
        out = bg("#f5e9d7") + circle(160,91,65,"#693c54")
        if changed:
            out += circle(160,91,65,"#ffc577")
            out += path("M114 136Q99 35 159 38Q219 35 207 136Q160 177 114 136","#462732")
            out += circle(160,88,32,"#9c5438") + rect(150,98,20,38,"#9c5438",8)
            out += path("M119 141Q160 104 201 141A65 65 0 0 1 119 141",TEAL)
            out += path("M127 85Q121 47 161 47Q195 48 195 81Q165 77 160 64Q143 83 127 85","#462732")
            out += circle(148,89,2.5,INK) + circle(172,89,2.5,INK)
            out += path("M154 103q6 6 12 0",stroke=PAPER,sw=2)
        else:
            out += text(160,108,"MS",48,PAPER,700,"middle")
        return out + text(160,202,"Mina Shah",27,INK,700,"middle",SERIF)
    if not changed:
        out = bg("#1d3846") + text(23,43,"To the pier",26,PAPER,700)
        out += line(24,62,295,62,"#83989c",1)
        for y,s in [(106,"East on Bay St"),(166,"Left on Mill St")]:
            out += text(74,y,s,21,"#fffdf1")
        out += path("M25 98h29m-10-10 10 10-10 10M50 172v-24H25l10-10m-10 10 10 10",stroke=GOLD,sw=4)
        return out + text(25,215,"Map couldn’t load",16,"#c5d6da")
    out = bg("#dce6d7") + rect(0,0,320,47,"#82bccb")
    out += path("M0 177H320M189 47V240M0 97H320M81 47V240M274 47V240",stroke="white",sw=17)
    out += path("M28 177H189V47",stroke="#c55130",sw=8)
    out += circle(28,177,9,"white",INK,3) + circle(189,47,10,INK,PAPER,3)
    out += text(158,31,"Pier",23,INK,700,"end")
    out += text(93,207,"Bay St",16,INK,700)
    return out + group(text(0,0,"Mill St",15,INK,700),"translate(217 159) rotate(-90)")
