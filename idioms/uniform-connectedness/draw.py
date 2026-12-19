from ink import *


def draw(side, changed):
    ground="#428cb3" if side else "#263745"
    out=bg(ground)
    for i,(x,y) in enumerate([(42,54),(278,54),(42,186),(278,186)]):
        if side:
            out+=circle(x,y,41,"#9fd8d8")+circle(x,y,34,"#f7dd98")+circle(x,y,26,"#82b665")
            out+=path(f"M{x-11} {y+2}v-14h22v14Z",PAPER)+path(f"M{x-17} {y-12}l17 -16l17 16Z",RUST)
        else:
            out+=circle(x,y,33,"#627483")+circle(x,y,24,INK,PAPER,2)+circle(x,y,14,"#101f2b")
    for j in range(2):
        y=54+j*132
        y2=240-y if changed else y
        if side:
            out+=line(60,y,260,y2,ground,31)+line(60,y,260,y2,"#663d2c",21)+line(60,y,260,y2,"#e6ab61",14)
            for i in range(1,20):
                out+=group(line(0,-8,0,8,"#8e5438",1.6),f"translate({60+i*10} {y+(y2-y)*i/20}) rotate({(1-2*j)*33 if changed else 0})")
        else:
            cord=f"M42 {y}C127 {y+38} 193 {y2+38} 278 {y2}"
            c=GOLD if j else "#ff805e"
            out+=path(cord,stroke=ground,sw=27)+path(cord,stroke=c,sw=15)
            out+=circle(42,y,12,c)+circle(278,y2,12,c)
    return out


def thumbnail():
    return pair(draw(1,False),draw(1,True)), "The same islands form different pairs when the bridges cross."
