from prop_art import place
from ink import *

PETROL = "#0d484d"
CREAM = "#fff1ce"
TANGERINE = "#f3762f"


def citrus(changed):
    out = circle(0, 0, 32, "#95c732" if changed else TANGERINE, PETROL, 4)
    out += circle(0, 0, 25, "none", CREAM, 3)
    for angle in range(0, 360, 45):
        out += group(line(0, 0, 0, 24, CREAM, 3), f"rotate({angle})")
    return out


def soda(changed):
    out = path("M-32 0H32L26 96H-26Z", "#cdf2f4" if changed else CREAM, PETROL, 5)
    out += path("M-25 18H25L20 89H-20Z", TANGERINE)
    out += line(-17, 29, -14, 74, CREAM, 5)
    for x, y in [(0, 33), (10, 43), (3, 62), (12, 76)]:
        out += circle(x, y, 3, CREAM)
    return out + place(citrus(changed), 28, -2, .69)


def recipe(changed):
    out = bg("#fffdf8" if changed else CREAM)
    out += rect(10, 10, 300, 220, "none", 12, PETROL, 4)
    out += path("M22 25H298M22 215H298", stroke=TANGERINE, sw=5)
    out += path("M44 57H65V86Q65 90 81 105V181H28V105Q44 90 44 86Z",
                "#834835" if changed else PETROL, PETROL, 4)
    out += rect(38, 50, 32, 15, "#e7b151" if changed else TANGERINE, 4, PETROL, 3)
    out += rect(28, 115, 53, 47, TANGERINE, 0, PETROL, 4)
    out += circle(54, 139, 12, "none", CREAM, 5)
    out += path("M92 122H110M101 113V131M181 122H205M195 111L206 122L195 133", stroke=PETROL, sw=5)
    out += place(citrus(changed), 145, 122, .83)
    return out + place(soda(changed), 247, 79)


def game(changed):
    out = bg("#a2d4df" if changed else CREAM)
    tile = "#669fab" if changed else PETROL
    for x in range(0, 320, 48):
        out += line(x, 0, x, 192, tile, 2)
    for y in range(0, 192, 48):
        out += line(0, y, 320, y, tile, 2)
    out += rect(0, 164, 320, 76, "#d1ad76" if changed else PETROL)
    out += rect(0, 166, 320, 41, "#ffddad" if changed else CREAM)
    out += line(0, 207, 320, 207, PETROL, 5)
    out += line(58, 224, 262, 224, CREAM, 7)
    for angle in [-45, 0, 45]:
        leaf = path("M0 0Q-34 -39 0 -75Q34 -39 0 0Z", "#79bc69" if changed else TANGERINE, PETROL, 4)
        leaf += line(0, -44, 0, 0, PETROL, 4)
        out += place(group(leaf, f"rotate({angle})"), 71, 136)
    out += path("M38 137H104L96 188H46Z", "#cc7543" if changed else PETROL, PETROL, 4)
    out += rect(32, 133, 78, 16, TANGERINE, 2, PETROL, 4)
    machine = "#48647e" if changed else PETROL
    out += rect(144, 23, 147, 169, machine, 14, PETROL, 4)
    out += rect(156, 36, 123, 37, CREAM, 8)
    out += line(168, 54, 221, 54, PETROL, 6)
    out += circle(256, 54, 13, "#ce4084" if changed else TANGERINE, PETROL, 3)
    out += rect(159, 85, 117, 91, "#bce2ea" if changed else CREAM, 7)
    out += rect(205, 78, 24, 22, PETROL, 4)
    return out + place(soda(changed), 216, 115, .63)


def draw(side, changed):
    return game(changed) if side else recipe(changed)
