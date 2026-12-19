from ink import *


def draw(side, changed):
    if side:
        out = bg("#231f32") + text(24,42,"Play on",25,"white",700)
        out += text(24,92,"Speaker",21,"white",700)
        out += path("M264 81l8 9 17-22",stroke="#74ebbd",sw=4)
        out += line(24,110,296,110,"#57505d",1)
        out += text(24,150,"Headphones",21,"#aba7b4")
        out += text(294,150,"Offline",15,"#c7bdce",400,"end")
        if changed:
            out += rect(17,177,286,44,"#484057",7) + text(160,205,"Connect headphones first",17,PAPER,400,"middle")
        return out
    out = bg("#ebeee8")
    for i,year in enumerate([1996,2019]):
        y = i*107+17
        active = changed and i==1
        out += rect(13,y,294,96,"#fffefa",8,TEAL if active else "#c4cec5",3 if active else 1)
        out += rect(29,y+15,47,66,RUST if i else TEAL,2) + line(35,y+17,35,y+78,GOLD,1)
        out += text(92,y+42,"Ocean atlas",23,INK,700,font=SERIF)
        out += text(93,y+68,f"{year} edition",17,"#656b6b")
        if active:
            out += path("M263 166l7 8 17-21",stroke=TEAL,sw=4)
    return out
