from ink import *
from window_art import frame, label


def controls(side, visible):
    result = ""
    for i, x in enumerate((92,228) if not side else (86,234)):
        if side:
            for cx in (x-30,x+30):
                result += circle(cx,170,25,PAPER)
        else:
            result += rect(x-58,143,116,57,INK,12)
            result += rect(x-55,146,110,48,"#fdf1cd",9)
            result += line(x,145,x,195,INK,3)
        if visible:
            if i:
                result += path(f"M{x-39} 170h20m38 0h20m-10-10v20", stroke=INK,sw=4)
            else:
                result += path(f"M{x-24} 160l-11 10 11 10M{x+24} 160l11 10-11 10",stroke=INK,sw=4)
    return result


def draw(side, changed):
    result = bg("#e4cc95" if not side else "#8fc4bd")
    if not side:
        result += path("M70 68V20H250V68",stroke=INK,sw=12)
        result += frame(14,40,292,177,"#c04d32",17)
        result += rect(31,59,258,68,"#3b302d",9)
        result += rect(39,67,158,52,"#ffdc91",3)
        result += label(118,101,"94.5 FM",25,INK,700,MONO)
        for x in range(213,281,10):
            for y in range(73,121,10):
                result += circle(x,y,3.1,"#171e21")
    else:
        result += frame(13,20,294,196,"#173e47",17)
        result += label(160,73,"94.5 FM",31,PAPER,700,MONO)
        for i in range(25):
            x = 40+10*i
            result += line(x,97,x,119 if i%4==0 else 108,"#86b2b1",2)
        result += path("M147 90h26l-13 13Z",GOLD)
        result += line(160,100,160,124,GOLD,3)
    return result + controls(side,not changed)
