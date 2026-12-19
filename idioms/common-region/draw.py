from ink import *
from grouping_art import treasure


def draw(side, changed):
    out=bg("#171f37" if side else "#eedbbb")
    for i in range(2):
        tray=(24+i*142,15,130,210) if changed else (24,15+i*110,272,100)
        out+=rect(*tray,"#354164" if side else "#fffbeb",21,"#859ab2" if side else "#b47c40",4)
    for i,c in enumerate(["#307abe","#e06927","#ecb731","#31896e"]):
        x,y=89+142*(i%2),65+110*(i//2)
        if side:
            out+=group(treasure(i),f"translate({x} {y})")
        else:
            out+=circle(x+4,y+5,32,"#c8baa1")+circle(x,y,32,c)+circle(x-10,y-12,9,"#ffffffa0")
    return out


def thumbnail():
    return pair(draw(0,False),draw(0,True)), "Four marbles stay in place as two trays group them first by row, then by column."
