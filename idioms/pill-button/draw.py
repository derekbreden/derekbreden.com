from ink import *


def draw(side, changed):
    if side:
        out = bg("#9daca8") + rect(66,-15,188,290,"#32383a",34)
        out += rect(80,18,160,50,"#161f20",7)
        out += text(160,50,"North Wind" if changed else "01",20,"#cdf8df",700,"middle")
        out += circle(160,148,63,"#141b1b") + circle(160,145,57,"#515b5b")
        return out + path("M145 120L185 145 145 170Z",PAPER)
    out = bg("#f1e1c6")
    for i,h in enumerate((9,22,38,25,50,31,16,33,11,29,46,22,37,55,25,10,36,31,17,44,24,12,32,15,8)):
        out += line(28+i*11,73-h*.65,28+i*11,73+h*.65,RUST,6)
    w = 248 if changed else 134
    x = 160-w/2
    out += rect(x,132,w,66,TEAL,33)
    out += path(f"M{x+27} 151l22 14-22 14Z","white")
    return out + text(x+61,173,"Play North Wind" if changed else "Play",22,"white",700)
