from ink import *


def oval(x, y, r, ratio, fill):
    return group(circle(0,0,r,fill),f"translate({x} {y}) scale(1 {ratio})")


def draw(side, changed):
    if side:
        out = bg("#ffedcf")+rect(0,104 if changed else 14,320,240,"#dcaa80")
        tilt=.08 if changed else .48
        for x,base,h,c in [(72,155 if changed else 95,99,TEAL),(185,175 if changed else 95,47,GOLD)]:
            h=h if changed else h*.66
            out += oval(x,base,36,tilt,"#98503b")
            out += rect(x-36,base-h,72,h,"#be6341")+oval(x,base,36,tilt,"#be6341")
            out += rect(x-37,base-h-7,74,14,c)+oval(x,base-h+7,37,tilt,c)
            out += oval(x,base-h-7,37,tilt,c)+oval(x,base-h-7,27,tilt,"#ffffff55")
        y=109 if changed else 159
        out += path(f"M77 {y}Q96 221 175 220Q252 221 277 {y}Z","#125162")
        out += oval(177,y,100,tilt,"#e1f4e2")+oval(177,y,90,tilt,"#398e93")
        return out
    out = bg("#1a3249")
    if changed:
        out += rect(0,173,320,18,"#93ceab")
    else:
        for x in range(4):
            for y in range(4):
                out+=rect(1+x*80,9+y*56,78,54,"#487784",4)
    for x in [41,279]:
        y=93 if changed else 47
        out+=rect(x-33,y,66,78 if changed else 34,"#5d8e91",3)
        out+=rect(x-33,y-(6 if changed else 37),66,7 if changed else 38,"#a4ced0",3)
    out += group(path("M0 -32L10 -10L35 -9L16 7L22 32L0 19L-22 32L-16 7L-35 -9L-10 -10Z",GOLD,"#ffdf88",3),
                 "translate(160 139)" if changed else "translate(160 92)")
    out += rect(105,92 if changed else 173,110,81 if changed else 40,"#ba5236",3)
    out += rect(105,86 if changed else 132,110,7 if changed else 43,"#f99852",3)
    return out
