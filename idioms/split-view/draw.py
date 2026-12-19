from ink import *


def draw(side, changed):
    if side:
        out = bg("#90513a")
        x = 11 if changed else 160
        for col,(lang, words) in enumerate([("Français",["Sur le lac,","une barque","sans rame."]),
                                            ("English",["On the lake,","a boat","without oars."])]):
            if not col and changed:
                continue
            left = x if col else 11
            out += rect(left,17,298 if changed else 149,206,PAPER,4,"#e4d2b7")
            out += text(left+14,55,lang,18,RUST,700,font=SERIF)
            for i,word in enumerate(words):
                out += text(left+14,100+i*32,word,19,INK,400,font=SERIF)
        return out
    x = 20 if changed else 148
    out = bg("#d4e2e2") + rect(7,16,306,208,"#fffefa",8)
    if not changed:
        for i,name in enumerate(["Ari","Lola","Nate","Kim"]):
            y = 33+45*i
            if i==1:
                out += rect(14,y,110,39,TEAL,6)
            out += text(27,y+26,name,18,"white" if i==1 else INK,700)
        out += line(132,16,132,224,"#bdcaca",1.5)
    out += text(x,58,"From Lola",21,TEAL,700)
    for i,s in enumerate(["Tea at six?", "I’ll bring", "the lemons."]):
        out += text(x,104+i*29,s,19,INK,400,font=SERIF)
    return out
