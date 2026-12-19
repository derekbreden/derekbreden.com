from ink import *


def details(items, color, dot, enlarged=False):
    icons = {
        "Pier 4": path("M0 16Q-13 1 -13 -5A13 13 0 1 1 13 -5Q13 1 0 16Z",color)
                  + circle(0,-5,5,"#2b3658" if color==PAPER else "#ffe9c3"),
        "Seat 9": rect(-11,-14,22,18,color,5) + rect(-16,1,32,10,color,3)
                  + path("M-12 9v6M12 9v6",stroke=color,sw=4),
        "8 pm": circle(0,0,14,"none",color,3) + path("M0-9V0L-7 4",stroke=color,sw=3),
    }
    x = 160 - 46*(len(items)-1)
    out = ""
    for item in items:
        if out:
            out += text(x-46,17,"·",63,dot,700,"middle",SERIF) if enlarged else circle(x-46,0,4.5,dot)
        out += group(icons[item],f"translate({x-14} 0)")
        out += text(x+15,9,item[-1] if item != "8 pm" else "8",25,color,700,"middle")
        x += 92
    return out


def thumbnail():
    out = rect(0,0,640,120,"#af4b35") + rect(12,10,616,100,"#ffe9c3",6)
    for x in (12,628):
        out += circle(x,60,15,"#af4b35")
    for x in (54,586):
        for y in range(16,104,16):
            out += line(x,y,x,y+7,"#c38961",3)
    ticket = details(["Pier 4", "Seat 9", "8 pm"], INK, RUST, True)
    out += group(ticket, "translate(0 60) scale(2)")
    out += rect(0,120,640,120,"#182241") + rect(12,130,616,100,"#2b3658",10)
    for j,h in enumerate([6,12,21,13,30,20,9,16,7]):
        for x in (39+11*j,601-11*j):
            out += line(x,180-h,x,180+h,"#6499a4",6)
    listing = details(["8 pm", "Pier 4"], PAPER, "#ffa59a", True)
    out += group(listing, "translate(0 180) scale(2)")
    return out, ("Two centered dots separate the pin, seat and clock on the ticket. "
                 "The listing has no seat, so one dot separates the clock and pin.")


def draw(side, changed):
    items = ["Pier 4", "8 pm"] if changed else ["Pier 4", "Seat 9", "8 pm"]
    if side:
        out = bg("#182241") + rect(11, 15, 298, 210, "#2b3658", 14)
        for j, h in enumerate([7, 15, 23, 34, 12, 28, 35, 29, 12, 18, 9, 15, 28, 35, 21, 15, 10, 21, 8]):
            out += rect(36 + j * 13.5, 67 - h, 6, 2*h, "#ffa59a" if j < 9 else "#9fded8", 3)
        out += text(160, 146, "The High Tides", 30, PAPER, 700, "middle")
        return out + group(details(items[-1:] + items[:-1], PAPER, "#ffa59a"), "translate(0 184)")
    out = bg("#af4b35") + rect(12, 31, 296, 186, "#833c2e", 4)
    out += rect(12, 25, 296, 186, "#ffe9c3", 4)
    for x in (12, 308):
        out += circle(x, 119, 11, "#af4b35")
    out += text(160, 60, "★   ADMIT ONE   ★", 16, RUST, 700, "middle")
    out += text(160, 99, "The High Tides", 32, INK, 700, "middle", SERIF)
    out += path("M32 116H288M32 168H288", stroke=RUST, sw=1.3)
    out += group(details(items, INK, RUST), "translate(0 142)")
    for x in range(25, 296, 12):
        out += line(x, 189, x + 4, 189, "#bf8150", 1.5)
    return out
