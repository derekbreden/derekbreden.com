from ink import *


def draw(side, changed):
    if side:
        out = bg("#acc77a")
        out += path("M180 -30Q135 67 195 139T174 280",stroke="#f4d592",sw=90)
        out += path("M180 -30Q135 67 195 139T174 280",stroke="#489bbe",sw=69)
        for x,y in [(35,40),(76,206),(280,125),(260,63),(63,103)]:
            out+=path(f"M{x} {y}l-5 -11m5 11l6 -8",stroke="#648b54",sw=4)
        if changed:
            out+=rect(48,12,224,216,"#a4dbed")
        out+=rect(144,148,32,69,"#653b29",4)
        for y,w,c in [(159,95,"#194336"),(119,76,"#1d6654"),(77,51,"#2f9571")]:
            out+=path(f"M{160-w} {y}L160 {y-w-7}L{160+w} {y}Q160 {y+30} {160-w} {y}",c)
        return out
    out=bg("#527197")
    for x in range(0,320,30):
        out+=line(x,0,x,240,"#779bba",5)
    out+=path("M129 0H320V240H192Z","#edb462")
    for y in range(18,240,30):
        for x in range(159+y//4,320,30):
            out+=circle(x,y,5,"#ffeead")
    if changed:
        out+=rect(49,10,222,220,"#fff")
    berry=path("M160 218Q89 181 73 106Q66 42 160 63Q254 42 247 106Q231 181 160 218Z","#e7473a","#fff",8)
    berry+=path("M160 52Q153 23 172 17Q179 29 171 47Q193 25 227 45L193 61Q219 65 226 87L169 72L154 106L142 74L93 87L118 61L94 36Q133 28 160 52Z","#126957","#fff",7)
    for j in range(4):
        for i in range(4-j):
            berry+=group(path("M-4 -6L4 -6L0 6Z","#fff49c"),f"translate({104+j*18+i*36} {118+22*j})")
    return out+berry
