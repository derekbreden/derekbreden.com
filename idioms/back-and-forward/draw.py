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


def toolbar(side, page):
    bar = rect(16,14,288,46,"#244c51",7)
    forward = side or page != 14
    back_ink = PAPER if side else "#91a7a7"
    if page == 14:
        bar += circle(41,37,19,GOLD)
        back_ink = INK
    bar += path("M48 26L36 37L48 48",stroke=back_ink,sw=5)
    bar += path("M81 26L93 37L81 48",stroke=PAPER if forward else "#91a7a7",sw=5)
    if side:
        bar += path("M133 26Q141 24 149 29Q157 24 165 26V48Q157 46 149 51Q141 46 133 48ZM149 29V51",stroke=PAPER,sw=3)
    else:
        bar += path("M135 35A14 14 0 1 1 138 46M132 26L135 36L145 32M149 29V37L155 41",stroke=PAPER,sw=3)
    return bar + label(233,46,f"{page} / 32",25,PAPER)


def route(side):
    out = bg("#e1c8af" if side else "#c4d5d5") + frame(10,8,300,221,"#fff9e7")
    out += toolbar(side,14)
    target = 160 if side else 61
    out += path(f"M259 100V89Q259 75 245 75H{target+14}Q{target} 75 {target} 89V99",stroke=RUST,sw=8)
    out += path(f"M{target-13} 89l13 13 13-13",stroke=RUST,sw=8)
    for x,page in ((61,9), (160,13), (259,14)):
        out += circle(x,152,41,"#fffdf8",RUST if x == target else "#abc9c0",6 if x == target else 3)
        out += group(pastry(page),f"translate({x} 152) scale(.71)")
        out += label(x,220,page,26,RUST if x == target else INK)
    return out


def thumbnail():
    return (route(0) + group(route(1), "translate(320 0)"),
            "From the pie on page 14, Back skips over the cake and returns to rolls on page 9. "
            "Previous goes to the cake on page 13.")


def draw(side, changed):
    page = (13 if side else 9) if changed else 14
    title = {9:"Spice rolls",13:"Mocha cake",14:"Cherry pie"}[page]
    result = bg("#e1c8af" if side else "#c4d5d5")
    result += frame(10,8,300,221,"#fff9e7")
    result += toolbar(side,page)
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
