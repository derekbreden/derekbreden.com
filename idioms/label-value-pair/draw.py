from ink import *


def label(temp, x, y, ink):
    if temp:
        icon = path("M-5 5V-10A5 5 0 0 1 5 -10V5A9 9 0 1 1 -5 5Z", "none", ink, 3)
        icon += line(0, -4, 0, 11, ink, 3) + circle(0, 11, 4, ink)
        icon += path("M11 -10h6m-6 7h4m-4 7h6", stroke=ink, sw=2)
    else:
        icon = path("M0-17C-4-8-14-2-14 5A14 14 0 0 0 14 5C14-2 4-8 0-17Z", ink)
        icon += path("M-8 5Q-7 11-2 12", stroke="#b9e3f2", sw=3)
    return group(icon, f"translate({x} {y})")


def reading(value, x, y, ink):
    return text(x, y, value, 33, ink, 700, "middle", MONO)


def draw(side, changed):
    if side:
        out = bg("#182f39")
        for i, (heat, wet) in enumerate([(27,64),(20,73),(16,91)]):
            y = 61+i*57
            out += rect(12,y,296,51,"#284955",5)
            sun = circle(41,y+26,9,GOLD)
            for a in range(0,360,45):
                sun += group(line(41,y+9,41,y+12,GOLD,2.5),f"rotate({a} 41 {y+26})")
            if i<2:
                out += sun
            if i>0:
                out += group(path("M-15 6Q-26 0 -17 -8Q-14 -10 -10 -9A12 12 0 0 1 12 -9Q27 -9 21 5Z",PAPER),
                             f"translate(51 {y+30})")
            if i==2:
                out += path(f"M39 {y+41}l-2 4m13-4-2 4m13-4-2 4",stroke="#92deff",sw=3)
            out += reading(heat,137,y+37,PAPER) + reading(wet,244,y+37,PAPER)
        if not changed:
            out += label(True,137,29,"#ffb169") + label(False,244,29,"#81cff4")
        return out
    out = bg("#efe6d7") + rect(16,30,288,184,"#b4a791",32)
    out += rect(16,24,288,184,"#fffaf2",32) + rect(32,41,256,133,"#b7d5c6",17,"#6e827a",3)
    out += line(160,60,160,156,"#89a99a",2)
    out += circle(160,192,8,"#c4b7a6")
    if not changed:
        out += label(True,95,77,INK)+label(False,224,77,INK)
    return out + reading(27,95,142,INK) + reading(64,224,142,INK)
