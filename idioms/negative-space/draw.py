from ink import *


def draw(side, changed):
    if side:
        out=bg("#214b55")
        out+=path("M104 106H286V163H261V142H239V169H212V137H104Z","#e2a141")
        out+=circle(94,121,71,GOLD)+circle(94,121,61,"none","#fff2a7",4)
        out+=line(160,113,277,113,GOLD,7)
        if not changed:
            out+=circle(81,120,33,"#214b55","#c28629",4)
    else:
        out=bg("#f8e3be")+rect(0,201,320,39,"#b98458")
        out+=rect(157,72,124,106,"#bd492b",41)
        if not changed:
            out+=rect(186,93,72,62,"#f8e3be",21)
        out+=path("M44 47H210V168Q210 203 175 203H79Q44 203 44 168Z","#e46036")
        out+=rect(44,147,166,14,"#ffe9bd")+rect(44,131,166,6,"#ffe9bd")
        out+='<ellipse cx="127" cy="47" rx="83" ry="16" fill="#fee4b3"/><ellipse cx="127" cy="47" rx="72" ry="10" fill="#593936"/>'
    return out


def thumbnail():
    return pair(draw(0,False),draw(0,True)), "Two mugs with the same outside contour. A gap shows through the first handle."
