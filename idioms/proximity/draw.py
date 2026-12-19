from ink import *


def trail():
    out = bg("#bed4c8") + rect(144,0,32,240,"#855538")
    out += rect(34,9,252,222,"#25473b",8) + rect(42,17,236,206,"none",5,"#f4eacc",2)
    for x,y,k in [(119,44,.73),(196,43,.8),(158,30,1.1)]:
        tree = path("M0 0L-14 18H-8L-23 38H23L8 18H14Z",PAPER) + rect(-3,36,6,9,PAPER)
        out += group(tree,f"translate({x} {y}) scale({k})")
    for y in (177,191,205):
        out += path(f"M101 {y}q10-10 20 0t20 0t20 0t20 0t20 0t20 0", stroke=PAPER, sw=5)
    return out


def draw(side, changed):
    if side:
        y = 148 if changed else 96
        return trail() + path(f"M119 {y}h82m-14-12 14 12-14 12",stroke=GOLD,sw=7)
    out = bg("#f5eddb")
    for x in (62,258):
        out += circle(x,120,51,"#c4d7ce" if x==62 else "#efc7b1")
    out += rect(29,134,66,14,"#d9802f",7)
    out += rect(27,121,70,15,"#663023",7)
    out += path("M28 120H96L79 132 64 122H28Z","#ffa720")
    out += rect(30,111,64,10,"#d74429",5)
    out += path("M29 111q8 8 16 0t16 0t16 0t16 0",stroke="#47873c",sw=7)
    out += path("M28 106C28 71 96 71 96 106Z","#f1a642")
    for x,y in ((44,96),(55,88),(66,96),(75,91),(84,98)):
        out += line(x,y,x+2,y-1,PAPER,2.5)
    out += path("M223 91Q261 76 293 91L258 159Z","#f4b32d","#ad582d",3)
    out += path("M224 91Q261 76 292 91",stroke="#ad582d",sw=10)
    for x,y in [(245,103),(271,100),(259,127)]:
        out += circle(x,y,8,"#bc3927")
    x = 184 if changed else 136
    return out + group(path("M0 19C-5 14 -29 -3 -16 -15Q-7 -23 0 -12Q7 -23 16 -15C29 -3 5 14 0 19", "#c33441"),
                       f"translate({x} 120)")
