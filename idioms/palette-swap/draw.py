from prop_art import *


def diver(colors):
    pixels = [
        "      ######     ",
        "    ##llllbb##   ",
        "   #llbbbbbbbm#  ",
        "  #lb########mb# ",
        "  #b#WWWWaaat#b# ",
        " ##b#Waaaaaat#b# ",
        "#b#b#aa#a#att#b# ",
        "#b#m#tttttttt#m# ",
        "#m#mb########bm# ",
        "#d ##mbbbbbbm##  ",
        "#m#lb########bl# ",
        "#m#bm#bWWWbm#mb# ",
        " ##md#mbWbm##md# ",
        "  ###m#####m###  ",
        "    #bd# #bd#    ",
        "  ##bbb# #bbb##  ",
        " #llllm# #mllll# ",
        " ######   ###### ",
    ]
    shades = dict(zip("dmbl", colors))
    shades.update({"#": "#13233b", "W": "#fffada", "a": "#97ede2", "t": "#42b5c2"})
    shapes = {k: "" for k in shades}
    for y, row in enumerate(pixels):
        for x, pixel in enumerate(row):
            if pixel != " ":
                shapes[pixel] += f"M{x*7} {y*7}h7v7h-7Z"
    return "".join(path(d, shades[k]) for k, d in shapes.items() if d)


def draw(side, changed):
    colors = [ORANGE, ORANGE if changed else BERRY]
    if side:
        out = bg("#1f4461")
        for x, y, size in [(121, 45, 8), (134, 27, 5), (281, 45, 8), (294, 27, 5)]:
            out += rect(x, y, size, size, "#8fdde1")
        for i, palette in enumerate(colors):
            x = 80 + i * 160
            out += rect(x-51, 186, 102, 8, "#13233b")
            out += place(diver(palette), x-60, 53)
            out += text(x, 221, f"P{i+1}", 20, CREAM, 700, "middle", MONO)
        return out
    out = bg("#f9ecd1")
    for i, palette in enumerate(colors):
        x = 85 + 150*i
        out += oval(x, 215, 58, 9, "#ddbc93")
        out += place(bottle(palette), x, 20, 1.28)
    return out
