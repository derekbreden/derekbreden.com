from ink import *


def draw(side, changed):
    if side:
        out = bg("#ffefd2")+rect(0,200,320,40,"#a56449")
        def bottle(x,y,c):
            return group(path("M-18 0H18V22Q48 40 48 60V147Q48 157 38 157H-38Q-48 157 -48 147V60Q-48 40 -18 22Z",c,INK,3)+
                         rect(-22,-8,44,21,INK,5)+rect(-47,63,94,66,PAPER)+circle(0,96,25,c)+
                         path("M-31 48L-25 42",stroke="#ffffff80",sw=6),f"translate({x} {y}) scale(1 {(204-y)/157})")
        back, front = bottle(193,28,"#8b3157"),bottle(128,66,"#e06a21")
    else:
        out=bg("#bde2bf")+path("M176 -20Q150 77 246 95T343 192",stroke="#71b8d5",sw=59)
        road="M-10 31L67 130H203Q257 130 291 254"
        out+=path(road,stroke="#afa589",sw=29)+path(road,stroke=PAPER,sw=24)
        def marker(x,y,c):
            return group(path("M0 124Q-61 55 -61 0A61 61 0 0 1 61 0Q61 55 0 124Z",c,PAPER,5)+circle(0,0,23,PAPER),f"translate({x} {y})")
        back,front=marker(193,87,"#2861b1"),marker(126,103,"#d93b2d")
    return out + (front+back if changed else back+front)


def thumbnail():
    return pair(draw(0,False),draw(0,True)), "Two pins stay put while the red one passes from in front of the blue pin to behind it."
