from ink import *


def draw(side, changed):
    out = bg("#b9d3b1" if side else "#8abb7f")
    if not changed:
        for x in range(0,320,80):
            for y in range(0,240,80):
                out += rect(x+2,y+2,76,76,"#e2e9bf" if side else "#b6d78c",5)
    if side:
        rail = "".join(rect(i,94,9,52,"#935336",2) for i in (5,25,45,65))
        rail += rect(0,103,80,7,INK)+rect(0,130,80,7,INK)
        out += rail+group(rail,"translate(160 0)")+group(rail,"translate(240 0)")
        out += group(rect(0,81,80,78,GOLD,4)+rail, "translate(91 -10) rotate(-18 40 120)" if changed else "translate(80 0)")
    else:
        tree = (circle(0,0,32,"#ffea91",INK,2)+circle(5,6,23,"#2f734b")+
                circle(-6,-5,22,"#469960")+circle(-11,-9,11,"#8cbe56")+
                circle(13,-6,5,"#f9d975")+circle(-9,11,5,"#ef9253"))
        for x,y in [(40,40),(40,120),(40,200),(120,200),(200,200)]:
            out += group(tree,f"translate({x} {y})")
        out += group(tree,"translate(160 80)" if changed else "translate(200 120)")
    return out
