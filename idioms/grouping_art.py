from ink import GOLD, INK, PAPER, TEAL, circle, group, line, path, rect


def bottle(x, y, color, jar=False):
    if jar:
        shape = rect(-32,-24,64,65,color,13)+rect(-34,-34,68,17,INK,6)
    else:
        shape = path("M-12 -39H12V-21Q27 -15 27 -3V34Q27 42 19 42H-19Q-27 42 -27 34V-3Q-27 -15 -12 -21Z",color)
        shape += rect(-15,-47,30,13,INK,4)
    return group(shape+circle(0,10,15,PAPER)+circle(0,10,9,color),f"translate({x} {y})")


def treasure(i):
    if i==0:
        return (circle(-16,0,18,"none",GOLD,10)+line(3,0,34,0,GOLD,10)+
                line(29,0,29,15,GOLD,8)+line(16,0,16,10,GOLD,8))
    if i==1:
        return (path("M-32 -12L-17 -28H17L32 -12L0 29Z","#3490e8")+
                path("M-32 -12L-17 -28H17L32 -12Z","#8fdffe")+
                path("M-12 -12L0 -28L12 -12L0 29Z","#65c2fd"))
    if i==2:
        return circle(0,0,28,GOLD,"#ab712e",3)+circle(0,0,21,"none","#b97732",3)+path("M0 -14L10 0L0 14L-10 0Z","#b97732")
    return path("M0 30L-28 2C-47 -25 -12 -39 0 -17C15 -39 45 -21 28 2Z","#eb5555")+circle(-17,-11,6,"#ffad95")
