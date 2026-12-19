from ink import *


def draw(side, changed):
    out = bg("#fcf1e5" if side else "#e2eeea")
    out += text(22,42,"Photo library",24,INK,700,font=SERIF)
    for i,label in enumerate(["All photos","Favorites"]):
        active = (i==1) == (side and not changed)
        x = 20+i*142
        out += rect(x,59,136,37,TEAL if active else "#ffffff",9)
        out += text(x+68,84,label,16,"white" if active else INK,700,"middle")
    if side and changed:
        for x,c in [(20,"#edb48f"),(162,"#85bdc4")]:
            out += rect(x,112,136,109,c,6)
            out += circle(x+40 if x==20 else x+99,145,17,"#fff3cd")
            out += path(f"M{x} 194l35-25 37 19 38-28 26 12v49H{x}Z","#527176")
            out += path(f"M{x} 192l38 13 54-18 44 19v15H{x}Z",INK)
    else:
        out += text(160,154,"No favorites" if side else "No photos yet",23,INK,700,"middle")
        out += text(160,190,"Show all photos" if side else "Import photos",17,TEAL,700,"middle")
    return out
