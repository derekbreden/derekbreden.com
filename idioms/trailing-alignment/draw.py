from ink import *


def draw(side, changed):
    if side:
        out = bg("#f2e6cd") + rect(22,8,276,224,"#fffcf3",3)
        out += text(46,50,"Market list",26,TEAL,700,font=SERIF)
        for y in (105,149,193):
            out += line(31,y,290,y,"#ccdad7",1)
        rows = [("Rye bread",114,"2"),("Blood oranges",154,"12"),("Limes",75,"6")] if changed else [
            ("Bread",72,"2"),("Oranges",99,"12"),("Limes",75,"6")]
        for i,(name,offset,count) in enumerate(rows):
            out += text(45,98+44*i,name,22,INK,400,font=SERIF)
            out += text(45+offset,98+44*i,count,22,RUST,700)
        return out
    out = bg("#173f3b") + rect(10,10,300,220,"none",1,"#88a69a",1)
    out += text(160,56,"LUNCH",28,GOLD,700,"middle",SERIF)
    out += line(33,68,287,68,"#88a69a",1)
    labels = ["Lentil soup","Mushroom pie","Pear tart"] if changed else ["Soup","Pie","Tart"]
    for i,(name,price) in enumerate(zip(labels,("6.50","12.00","5.00"))):
        y = 107+i*44
        out += text(31,y,name,21,PAPER,400,font=SERIF) + text(288,y,price,21,PAPER,400,"end",MONO)
    return out
