from ink import *
from window_art import frame, label

ITEMS = [("Chair", "80 cm", "$240"), ("Lamp", "140 cm", "$95")]


def furniture(lamp):
    if lamp:
        body = path("M0-4V-129M-20-3H20",stroke="#433c35",sw=6)
        body += circle(0,-100,12,"#ffed8e")
        body += path("M-31-94L-19-140H19L31-94Z","#c55c33")
        body += path("M-31-94L-19-140H8L16-94Z","#f0a34b")
        body += path("M-15-94l6-46",stroke="#ffdc93",sw=3)
        body += line(17,-94,17,-76,"#433c35",1.6) + circle(17,-75,3,"#433c35")
        return body
    body = path("M-30-2l7-28M30-2l-7-28",stroke="#6c4534",sw=6)
    body += rect(-32,-80,64,56,"#195155",14)
    body += rect(-29,-78,58,43,"#27847f",12)
    for x in [-13, 0, 13]:
        body += circle(x,-58,2.3,"#155555")
    body += rect(-37,-48,74,28,"#16474a",7)
    body += rect(-28,-42,56,16,"#4eaaa0",6)
    for x in [-39, 26]:
        body += rect(x,-50,13,29,"#226768",6)
    return body


def draw(side, changed):
    result = bg("#f4ddbf" if side else "#c5d8d4")
    if side:
        result += rect(0,118,320,122,"#a67151")
        result += rect(0,137,320,7,"#74432d")
        for i,(name,height,price) in enumerate(ITEMS):
            x = 83+154*i
            result += group(furniture(i),f"translate({x} 133) scale(.85)")
            fill = "#ffdc79" if i==changed else PAPER
            result += frame(x-62,148,124,75,fill,2)
            result += label(x,168,name,18)
            result += rect(x-45,175,90,6,"#d3cbb9",3)
            result += rect(x-45,175,90 if i else 51,6,TEAL,3)
            result += label(x,199,height,17,INK,400)
            result += label(x,217,price,15,INK,400)
        return result
    result += frame(11,14,298,208,"#f7dfc0")
    result += rect(11,168,179,44,"#c29166")
    result += rect(190,14,119,208,PAPER,8)
    result += group(furniture(False),"translate(65 186)") + group(furniture(True),"translate(148 186)")
    x, y, w, h = (113,40,70,153) if changed else (21,98,88,95)
    result += rect(x,y,w,h,"none",1,"#0d4b9c",2)
    for cx in [x,x+w]:
        for cy in [y,y+h]:
            result += rect(cx-3,cy-3,6,6,PAPER,0,"#0d4b9c",1.5)
    name, height, price = ITEMS[changed]
    result += text(202,51,name,20,INK,700)
    result += group(furniture(changed),"translate(283 58) scale(.28)")
    result += rect(202,131,92,8,"#d3cbb9",4)
    result += rect(202,131,92 if changed else 53,8,TEAL,4)
    result += line(202,65,294,65,"#bdc9b5",1.5)
    for y, field, value in [(94,"Height",height),(170,"Price",price)]:
        result += text(202,y,field,16,MUTED)
        result += text(202,y+26,value,21,INK,700)
    return result
