from ink import *


def draw(side, changed):
    if not side:
        out = bg("#20282f")
        out += circle(44,41,22,"none","#abc6cf",3) + circle(44,41,12,"#65919d")
        out += text(83,49,"Exposure",23,"white",700)
        out += text(299,48,"Auto",18,GOLD,400,"end")
        out += rect(12,81,296,43,"#394850",6)
        out += text(27,110,"Advanced",19,PAPER,700)
        out += path("M268 98l9 9 9-9" if changed else "M272 94l9 9-9 9",stroke="white",sw=3)
        if changed:
            for i,(name,value) in enumerate([("Shutter","1/250"),("Aperture","f/8")]):
                out += text(29,164+i*45,name,19,PAPER) + text(289,164+i*45,value,18,GOLD,400,"end")
        return out
    out = bg("#e8e3d7") + text(20,43,"Deliver to",26,INK,700)
    for i,name in enumerate(["Home","Locker"]):
        selected = changed and i==1
        out += rect(20+144*i,65,135,53,TEAL if selected else PAPER,7)
        out += text(87+144*i,99,name,20,PAPER if selected else INK,700,"middle")
    if changed:
        for i,place in enumerate(["West Garage","Union Square"]):
            out += circle(38,157+i*43,9,PAPER,MUTED,2)
            out += text(62,164+i*43,place,19)
    return out
