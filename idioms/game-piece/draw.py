from ink import *
from projection_art import Camera, TRI, shop


def draw(side, changed):
    if side:
        out=bg("#90b776")
        for x in (80,238):
            camera=Camera(TRI,.70,(x,110),(50,50,50))
            out+=camera.face([(-22,-22,-7),(128,-22,-7),(128,128,-7),(-22,128,-7)],"#e3d3a4","#547b61",2)
        out+=path("M0 192L320 192V223H0Z","#f0e2b4")
        for x in range(0,320,41):
            out+=line(x,207,x+22,207,"#ae9c72",4)
        scene=shop(Camera(TRI,.70,(80,110),(50,50,50)))
        return out+group(scene.removeprefix(bg("#d8e8dd")),f"translate({158 if changed else 0} 0)")
    out=bg("#193c45")
    for x,y in [(-27,270),(62,174),(187,151),(309,178),(368,67)]:
        out+=circle(x,y,58,"#57867d",GOLD,2)+circle(x,y,40,"#38675f")
    x,y=(187,151) if changed else (62,174)
    piece = '<ellipse cy="9" rx="54" ry="19" fill="#843730"/><ellipse rx="54" ry="19" fill="#dd6d38"/>'
    piece+=path("M-32 -13Q-16 -29 -20 -57L-41 -43L-53 -64L-28 -94L-23 -116L-6 -101Q42 -101 33 -14Z","#ffeece",INK,3)
    piece+=path("M-4 -99Q39 -95 33 -15H18Q24 -62 -4 -99Z","#b96332")
    piece+=circle(-23,-78,5,INK)+rect(-40,-19,81,17,"#ffd588",6,INK,2)
    return out+group(piece,f"translate({x} {y})")


def thumbnail():
    return pair(draw(1,False),draw(1,True)), "An entire shop and its patch of ground move together between the two lots."
