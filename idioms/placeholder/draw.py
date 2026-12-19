from ink import *


def tools(filled):
    out = bg("#2e6868")
    holes = " ".join(f"M{x} {y}h.2" for x in range(10, 320, 20) for y in range(10, 240, 20))
    out += group(path(holes, stroke="#56918a", sw=4), "translate(0 1.5)")
    out += path(holes, stroke="#225354", sw=4)
    dark, steel, shine = "#103b40", "#abbfca", "#edf7f5"
    hammer = rect(42, 39, 27, 174, dark, 10)
    hammer += path("M9 32H34L40 36H69Q99 36 108 68Q89 55 71 60L40 60 34 65H9Z", dark)
    out += group(hammer, "translate(3 5)")
    out += rect(45, 41, 21, 159, "#f4b545", 6) + rect(48, 44, 5, 154, "#ffda79", 2)
    out += rect(39, 116, 33, 96, "#eda023", 10)
    out += rect(39, 115, 28, 94, "#ffbe38", 9)
    for y in range(133, 197, 12):
        out += line(46, y, 60, y, "#d6881c", 3)
    out += path("M9 32H34L40 36H69Q99 36 108 68Q89 55 71 60L40 60 34 65H9Z",steel)
    out += path("M9 32H34L40 36H69Q99 36 108 68Q86 42 69 45H40L34 40H9Z",shine)
    out += path("M34 34V63M41 38V58",stroke="#667d89",sw=3)
    out += rect(47, 33, 16, 6, "#c68121", 2)
    wrench = ("M143 26L143 53 159 64 175 53V26C200 40 198 74 173 86"
              "L173 168A28 28 0 1 1 145 168L145 86C120 74 118 40 143 26Z")
    out += path(wrench, dark)
    if filled:
        out += path(wrench, steel, shine, 2)
        out += path("M143 26V53L159 64 175 53V26L181 31V57L159 72 137 57V31Z",shine)
        out += path("M132 71Q135 75 145 81V168L151 163V79Z",shine)
        out += rect(154, 86, 10, 75, "#758f9e", 5)
        out += path("M159 174L175 183V201L159 210 143 201V183Z",dark,shine,4)
    else:
        out += f'<g stroke-dasharray="6 7" stroke-dashoffset="3">{path(wrench, stroke="#b4e1cf", sw=3)}</g>'
    for mirror in (False, True):
        grip = path("M0 92Q-26 112 -30 140Q-36 167 -29 201",stroke=dark,sw=26)
        grip += path("M0 92Q-26 112 -30 140Q-36 167 -29 201",stroke=steel,sw=17)
        grip += path("M-25 126Q-37 155 -29 201",stroke="#a63227",sw=24)
        grip += path("M-27 126Q-37 155 -31 199",stroke="#ff6847",sw=19)
        grip += path("M-34 130Q-41 159 -36 190",stroke="#ff9a68",sw=4)
        grip += path("M-24 28L-5 28V62Q-14 70 0 75V107Q-28 98 -24 63Z",steel)
        grip += path("M-24 28H-16V68L-24 81Z",shine)
        out += group(grip, f'translate(258 0) scale({-1 if mirror else 1} 1)')
    out += circle(258,88,22,"#829ca9") + circle(258,86,20,steel) + circle(258,86,10,"#566d78")
    return out + line(254,90,262,82,shine,3)


def portrait(i):
    skin = ["#f5ae78","#a7543c","#efb77c","#c2754b","#f5ba8b","#984931"][i]
    hair = ["#442638","#201a35","#bb4a28","#262031","#393554","#27172a"][i]
    shirt = ["#076960","#ffb536","#2e507e","#d6512c","#bc3543","#fff3bd"][i]
    base = ["#ffcc6e","#f59986","#b0dfe2","#ffe392","#87d8c8","#b9aeed"][i]
    clip = f"portrait-{i}"
    out = f'<defs><clipPath id="{clip}">{circle(0,0,45,"white")}</clipPath></defs><g clip-path="url(#{clip})">'
    out += circle(0,0,45,base)
    if i in (0,2,4):
        out += rect(-27,-33,54,62,hair,19)
    if i == 1:
        for x,y in [(-21,-13),(-15,-24),(0,-29),(15,-24),(21,-13)]:
            out += circle(x,y,13,hair)
    out += path("M-37 50Q-35 19 0 19Q35 19 37 50Z",shirt)
    out += rect(-8,7,16,21,skin,7)
    for x in (-20,20):
        out += circle(x,-3,5,skin)
    out += rect(-20,-29,40,48,skin,19)
    if i in (0,3,4):
        out += path("M-22 -6Q-27 -35 0 -34Q25 -35 22 -6Q12 -7 9 -20Q3 -10 -22 -6Z",hair)
    else:
        out += path("M-21 -7Q-27 -33 0 -32Q22 -33 22 -7L14 -17Q1 -13 -16 -17Z",hair)
    if i==5:
        out += path("M-25 -12Q-25 -38 0 -38Q22 -38 22 -12Z","#157e76")
        out += rect(-25,-19,50,9,"#43b3ac",4)
    if i==3:
        out += path("M-20 0Q0 15 20 0Q21 22 0 22Q-21 22 -20 0Z",hair)
    for x in (-8,8):
        out += circle(x,-2,2.1,"#24192b")
        if i in (2,4):
            out += circle(x,-2,7,"none",hair,2)
    if i in (2,4):
        out += line(-1,-2,1,-2,hair,2)
    out += path("M-5 8Q0 14 5 8",stroke="white" if i==3 else "#70322d",sw=2)
    return out + "</g>"


def draw(side, changed):
    if not side:
        return tools(changed)
    out = bg("#f7f3eb")
    for i in range(6):
        if i==4 and not changed:
            face = circle(0,0,45,"#dfe4ee")
            face += '<circle r="44" fill="none" stroke="#62718d" stroke-width="3" stroke-dasharray="6 5"/>'
            face += circle(0,-12,14,"#8b9ab4")
            face += path("M-25 24Q-25 5 0 5Q25 5 25 24Q0 39 -25 24Z","#8b9ab4")
            face += circle(32,31,15,TEAL,"#f7f3eb",3)
            face += path("M25 31H39M32 24V38",stroke="white",sw=3.5)
        else:
            face = portrait(i)
        out += group(face, f"translate({56 + 104*(i%3)} {64 + 110*(i//3)})")
    return out
