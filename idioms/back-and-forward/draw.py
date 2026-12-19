from ink import *
from window_art import frame, label


def pastry(page):
    if page == 14:
        item = circle(0,0,48,"#c4793a") + circle(0,0,43,"#8d283d")
        for a in range(0,360,15):
            item += group(circle(0,-44,5,"#ffcc81"), f"rotate({a})")
        for a in [35,125]:
            strips = "".join(line(x,-h,x,h,"#ffc76b",6) for x,h in [(-30,29),(-10,40),(10,40),(30,29)])
            item += group(strips, f"rotate({a})")
        return item
    if page == 9:
        roll = circle(0,0,23,"#be6227") + circle(0,0,20,"#f5b75b")
        roll += path("M0 0q4 4 6-1Q7-9-3-8Q-14-5-9 6T10 10T10-12Q-4-24-17-6", stroke="#954021",sw=4)
        return "".join(group(roll, f"translate({x} {y}) rotate({angle})") for x,y,angle in [(2,-25,45),(-23,15,-20),(22,18,80)])
    cake = path("M-45-2L26-31Q46-19 44 2L-45 32Z", "#79382d")
    cake += path("M-45 9L44-18v7L-45 17ZM-45 22L44-5v7L-45 29", "#f5be8a")
    cake += path("M-45-3L21-42Q47-37 44-23L-45 3Z", "#50281e")
    cake += circle(21,-40,8,"#c7393a")
    return cake + path("M21-44q0-9 9-11", stroke=TEAL, sw=2.5)


def draw(side, changed):
    page = (13 if side else 9) if changed else 14
    title = {9:"Spice rolls",13:"Mocha cake",14:"Cherry pie"}[page]
    result = bg("#e1c8af" if side else "#c4d5d5")
    result += frame(14,12,292,211,"#fff9e7")
    result += rect(21,18,278,45,"#244c51",6)
    result += path("M51 29L40 40L51 51",stroke="#91a7a7" if changed and not side else PAPER,sw=3.5)
    result += path("M78 29L89 40L78 51",stroke=PAPER if changed or side else "#91a7a7",sw=3.5)
    result += text(119,48,"Page "+str(page),21,PAPER,700)
    result += text(277,47,"of 32",16,"#cbe0d8",400,"end")
    result += rect(26,75,126,136,"#abc9c0",3)
    for x in range(36,150,18):
        result += line(x,75,x,211,"#cfe0d0",7)
    result += circle(89,146,58,"#789c96") + circle(89,143,58,"#fffdf8")
    result += circle(89,143,54,"none",TEAL,1.3)
    result += group(pastry(page),"translate(89 143)")
    result += label(229,106,title.split()[0],26,"#833224",700,SERIF)
    result += label(229,132,title.split()[1],26,"#833224",700,SERIF)
    result += line(178,149,280,149,"#d39551",2)
    result += label(229,179,"Serves 8",17,MUTED,400,SERIF)
    return result
