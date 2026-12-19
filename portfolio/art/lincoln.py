#!/usr/bin/env python3
"""Lincoln, Nebraska, by day and night. Run with Python 3 and Pillow."""

from pathlib import Path
from random import Random

from PIL import Image, ImageDraw


OUT = Path(__file__).resolve().parents[2] / "site/art/lincoln.png"
SIZE = (240, 52)
# Sky, limestone and brick, glass, foliage, gilding.
INK = {
    ".": "000000", "W": "fffdf0", "w": "fff3aa", "a": "ffc852", "b": "efaf4c",
    "L": "ffe8a6", "l": "ffbe61", "s": "e79045", "r": "c35532", "R": "883929",
    "h": "eab674", "H": "c78f62", "B": "8cbcd3", "c": "5184a6", "C": "315277",
    "D": "2b3642", "K": "211d1c", "i": "bce5f2", "I": "fff8cf",
    "j": "e2d351", "J": "b6be44", "g": "86a63a", "G": "49843b", "p": "27603e",
    "P": "203e2e", "Y": "ffe866", "y": "ffb426", "o": "ff721c", "F": "e03c28",
}
PENS = {symbol: index for index, symbol in enumerate(INK)}
NIGHT = {
    "W": "4a5a69", "w": "424d55", "a": "423e3a", "b": "443a32",
    "L": "d8a161", "l": "9b6c41", "s": "69513c", "r": "48372c", "R": "271f22",
    "h": "394453", "H": "293549", "B": "526d92", "c": "3c516e", "C": "233654",
    "D": "152131", "K": "111624", "i": "8fc8ef", "I": "ffcf75",
    "j": "62908f", "J": "386e70", "g": "255259", "G": "1a3d48", "p": "142a38",
    "P": "111c24", "Y": "fff4be", "y": "f7d917", "o": "ff7a38",
}
skyline = Image.new("P", SIZE)
skyline.putpalette(bytes.fromhex("".join(INK.values())))
draw = ImageDraw.Draw(skyline)


def box(ink, x, y, u, v):
    draw.rectangle((x, y, u, v), PENS[ink])


def dash(ink, x, y, width=1):
    box(ink, x, y, x + width - 1, y)


def sprite(x, y, rows):
    for dy, row in enumerate(rows):
        for dx, ink in enumerate(row):
            if ink != ".":
                draw.point((x + dx, y + dy), PENS[ink])


def clouds():
    for x, y, profile in [
        (2, 21, [(0, 48), (6, 40), (10, 38), (13, 33), (14, 23), (17, 21)]),
        (67, 9, [(0, 31), (4, 25), (10, 22), (14, 20), (16, 18)]),
        (114, 18, [(0, 17), (6, 13)]),
        (177, 15, [(0, 56), (5, 49), (15, 41), (19, 39), (20, 31), (23, 29), (24, 27)]),
    ]:
        for dy, (left, right) in enumerate(profile):
            box("w" if dy == 0 else "W", x + left, y - dy, x + right, y - dy)
        dash("a", x + 6, y + 1, (profile[0][1] - 12) // 2)
    for x, y, w in [(54, 21, 5), (27, 24, 14), (58, 9, 5), (83, 12, 9),
                    (102, 9, 3), (165, 15, 8), (201, 18, 14), (218, 18, 4)]:
        dash("W", x, y, w)
    sprite(36, 5, ["CC...C", "..C.C.", "...C.."])
    sprite(45, 9, ["C..C", ".CC."])
    sprite(115, 11, ["CC..C", "..CC."])


def distant_city():
    rng = Random(201)
    x = 0
    while x < SIZE[0]:
        width = rng.randrange(4, 11)
        y = rng.randrange(29, 40)
        face, shade = rng.choice([("a", "b"), ("b", "h"), ("h", "H")])
        box(face, x, y, x + width, 41)
        box(shade, x + width - 2, y, x + width, 41)
        if rng.randrange(2):
            box(face, x + 1, y - 2, x + 3, y)
        x += width + 1
    x = 0
    while x < SIZE[0]:
        width = rng.randrange(4, 13)
        y = rng.randrange(36, 41)
        draw.ellipse((x - 3, y, x + width, 45), PENS[rng.choice("jJJ")])
        x += width - 2


def downtown():
    for x, y, width, side, wall, shade, glass in [
        (24, 33, 12, 4, "l", "s", "r"), (36, 25, 7, 3, "s", "r", "R"),
        (46, 29, 9, 3, "L", "s", "C"), (60, 22, 8, 3, "B", "c", "C"),
        (96, 22, 9, 4, "l", "s", "R"), (112, 31, 11, 3, "s", "r", "R"),
        (188, 27, 7, 3, "l", "s", "R"), (209, 32, 12, 5, "L", "s", "R"),
    ]:
        box(wall, x, y, x + width, 41)
        box(shade, x + width, y, x + width + side, 41)
        box(shade, x + 2, y - 1, x + 5, y)
        dash("I", x, y, width)
        for v in range(y + 2, 40, 3):
            for u in range(x + 1, x + width - 1, 3):
                dash(glass, u, v, 2)
            dash(glass, x + width + 1, v, side - 1)
    box("l", 102, 18, 107, 21)
    box("s", 106, 18, 107, 21)
    dash("I", 102, 18, 4)
    dash("l", 96, 21, 6)
    box("L", 102, 21, 103, 35)

    # Art Deco crown above O Street.
    x, y = 51, 17
    box("r", x + 3, y, x + 8, 37)
    box("l", x + 3, y, x + 5, 37)
    box("s", x + 1, y + 2, x + 9, 37)
    box("L", x + 1, y + 2, x + 6, 37)
    box("r", x, y + 5, x + 10, 37)
    box("l", x, y + 5, x + 7, 37)
    for u in [2, 4, 6, 9]:
        box("R" if u == 9 else "C", x + u, y + 5, x + u, 36)
        for v in range(y + 7, 36, 3):
            dash("s", x + u, v)
    dash("I", x + 2, y + 2, 5)

    # A blue-glass high-rise with a warm reflection along the west edge.
    box("C", 74, 17, 89, 38)
    box("c", 74, 17, 84, 38)
    box("C", 76, 15, 87, 16)
    dash("i", 76, 15, 7)
    for y in range(18, 38, 2):
        dash("B", 74, y, 11)
        dash("c", 86, y, 4)
        dash("i", 75, y, max(1, 24 - y))
    for x in [76, 79, 82]:
        box("B", x, 17, x, 33)
    dash("I", 77, 18, 3)
    dash("i", 77, 20, 2)
    dash("c", 77, 14, 5)
    box("L", 73, 17, 74, 38)
    box("s", 84, 17, 85, 38)

    # Low brick warehouses in the Haymarket.
    for x, y, width in [(39, 34, 14), (55, 31, 16), (72, 35, 10), (85, 32, 11), (193, 35, 12)]:
        box("R", x, y, x + width + 3, 41)
        box("r", x, y, x + width, 41)
        dash("L", x, y, width)
        dash("s", x, y + 1, width + 1)
        for u in range(x + 1, x + width, 3):
            box("D", u, y + 3, u + 1, y + 4)
            dash("C", u, y + 3)
    for x, y in [(58, 34), (67, 34), (86, 35), (95, 35), (49, 37), (103, 27), (40, 27), (116, 33)]:
        dash("Y", x, y, 2)
    box("D", 90, 26, 90, 31)
    sprite(91, 26, ["FF..", "FFFF", "..FF"])


def capitol():
    # The Sower, tiled gold dome, colonnade, and long ribs of the tower.
    sprite(149, 1, [
        "......D......",
        ".....DD.D....",
        "......DD.....",
        ".....DD......",
        ".....DD......",
        "....rRRR.....",
        "....yYYos....",
        "...yIIYyoo...",
        "..sIYYYyyoR..",
        "..yYYYyyooR..",
        "..syooyorrR..",
        ".sLLLLllssrR.",
        "..lDlDlDRRR..",
        "..lDlDlDRrR..",
        "..lClClCRrR..",
        ".rLLLlllsssR.",
        ".srssssrrrRR.",
        ".sLIILILllrR.",
        *([".sLClClCsrRR.", ".sLClClCsrRR.", ".sLclclcsrRR."] * 4),
        "slLClClClsrRR",
        "sLLllLlllsrrR",
        "sLlLsLsLlsrrR",
        "sLlLsLsLlsrrR",
        "sLlLsLsLlsrrR",
    ])
    for x in (131, 162):
        box("r", x, 36, x + 18, 41)
        box("l", x, 36, x + 15, 41)
        dash("I", x, 36, 16)
        for u in range(x + 1, x + 16, 2):
            box("R", u, 38, u, 40)
    for x in (130, 143, 163, 176):
        box("s", x, 35, x + 4, 41)
        box("L", x, 35, x + 2, 41)
        dash("I", x, 35, 3)
    sprite(146, 33, [
        "....sLLLlllsrrR....",
        "..sLLllsslllsrrRR..",
        "sLLIlLLLLLlllsrrRRR",
        "sLllLLrRrLLlllsrsrR",
        "sLslLlDDDlLlslsrsrR",
        "sLslLlDKDlLlslsrsrR",
        "sLslLlDKDlLlslsrsrR",
        "sLslLlDKDlLlslsrsrR",
        "sLllLLlllLLlllsrrrR",
    ])
    for i in range(3):
        dash("I" if i % 2 == 0 else "s", 151 - i, 42 + i, 6 + 2 * i)


POPLAR = [
    "..g..",
    ".jjG.",
    ".jgg.",
    ".JgG.",
    "jJggG",
    "jggGG",
    "JggGp",
    "JgGgp",
    "gGgGp",
    "gGGpp",
    ".Gpp.",
    "..P..",
    "..P..",
]

REDBUD = [
    "..jjg..",
    ".jjJgG.",
    "jJgJggG",
    "JggggGG",
    ".gGGGpp",
    "..Gppp.",
    "...P...",
    "...P...",
]

ELM = [
    "....jjJJ...",
    "..jjJJggg..",
    ".jjJgggggG.",
    ".JJggggGGG.",
    "jJgggGGJggG",
    "JggGGggggGp",
    "ggGGGGgGGGp",
    ".GGppGGGpp.",
    "..ppPpppp..",
    "....PPP....",
    ".....P.....",
    ".....P.....",
]

OAK = [
    ".....JJJg......",
    "...jjJJgggg....",
    "..jJJggggJggG..",
    "..JggggJJgggGG.",
    "..gggGGggggGGG.",
    ".JJgGGGggGGpgGG",
    "jJggGgggGGgggGG",
    "JggGgggGGGgGGGp",
    "ggGGGGGGpgGGGpp",
    ".GGppGGGGGGppp.",
    "..pppGGGpppp...",
    "....pPPpppP....",
    ".....P.PPP.....",
    "......PP.......",
    "......PP.......",
    "......PP.......",
]


def tree(x, y, leaves):
    r = len(leaves[0]) // 2
    dash("G", x - r // 2, y, 2 * r + 1)
    if y < 45:
        light = str.maketrans("JgGpP", "jJgGG")
        leaves = [row.translate(light) for row in leaves]
    sprite(x - r, y - len(leaves), leaves)


def park():
    box("h", 0, 42, 239, 43)
    box("G", 135, 42, 175, 43)
    box("J", 0, 44, 239, 51)
    dash("j", 30, 44, 39)
    dash("j", 99, 44, 66)
    dash("j", 142, 45, 40)
    dash("j", 174, 46, 34)
    dash("j", 15, 48, 50)
    dash("j", 84, 49, 45)
    dash("g", 38, 46, 61)
    dash("g", 172, 47, 33)
    for i in range(1, 8):
        dash("L", 149 - i, 44 + i, 10 + 2 * i)
        dash("l", 148 - i, 44 + i)
        dash("j", 159 + i, 44 + i, 2)
    dash("l", 155, 47, 7)
    dash("l", 143, 50, 9)
    dash("I", 150, 46, 4)
    dash("I", 157, 51, 8)
    capitol()
    for y, leaves, centers in [
        (43, REDBUD, [4, 8, 12, 22, 28, 35, 43, 68, 73, 78, 94, 101, 119, 125,
                       130, 180, 185, 191, 205, 211, 222, 228, 232]),
        (44, ELM, [0, 30, 39, 52, 77, 97, 122, 189, 207, 237]),
        (44, OAK, [8, 228]),
        (45, POPLAR, [18, 132, 175, 215, 220]),
        (46, REDBUD, [49, 68, 90, 119, 128, 141, 167, 177, 194, 211, 232]),
        (47, ELM, [12, 44, 102, 195, 225]),
        (49, OAK, [3, 35, 109, 202, 236]),
    ]:
        for x in centers:
            tree(x, y, leaves)

    sprite(54, 39, [".....Yoo...", ".....FCiI..", "oFFFoFFFFoI", "FRDDRFFRDDR", "..KK....KK."])

    for x, y in [(0, 50), (24, 51), (68, 49), (82, 52), (111, 51), (128, 50),
                 (184, 50), (212, 51), (228, 52)]:
        sprite(x, y - 3, ["..g..g...", "...gg..g.", ".ggGggg..", "ggGGGgggg"])
    for x, y in [(12, 51), (44, 50), (90, 50), (135, 51), (170, 49), (223, 50)]:
        sprite(x, y - 3, ["..Y..", "I.g.o", "gGGGg", ".ggg."])
    for x, y in [(20, 51), (63, 49), (75, 51), (123, 51), (197, 51), (235, 51)]:
        sprite(x, y - 2, ["..I", "Y.G", "gGg"])


def sunlight():
    # The nearest cloud cuts across the lower edge of the sun.
    sprite(196, 2, [
        "....WWWWW....",
        "..WWWWWWWWW..",
        ".WWWWWWWWWWW.",
        ".WWWWWWWWWWW.",
        "WWWWWWWWWWWWW",
        "WWWWWWWWWWWWW",
        "WWWWWWWWWWWWW",
        ".WWWWWWWWWWW.",
    ])
    dash("w", 193, 10, 19)
    dash("w", 211, 8, 7)
    dash("W", 190, 8, 4)


def night():
    skyline.putpalette(bytes.fromhex("".join(NIGHT.get(k, v) for k, v in INK.items())))
    for x, y in [(18,4), (27,9), (53,3), (122,5), (137,12), (174,6), (221,5), (237,20)]:
        dash("I", x, y)
    sprite(49, 13, [".i.", "iYi", ".i."])
    sprite(184, 3, [".i.", "iYi", ".i."])
    sprite(8, 3, ["...YY.", "..YY..", ".YY...", ".YY...", ".YYY..", "..YYYY", "...yy."])
    for x, y in [(25,35), (31,35), (37,30), (40,33), (62,24), (64,30), (74,24),
                 (79,22), (82,26), (86,20), (87,28), (97,24), (100,30), (102,27),
                 (116,33), (189,29), (192,32), (211,34), (217,34), (143,39), (166,39)]:
        dash("I" if x % 2 else "y", x, y, 2)
    for x in (152, 154, 156):
        dash("I", x, 14)
        dash("Y", x, 31)


if __name__ == "__main__":
    clouds()
    distant_city()
    downtown()
    park()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    daylight = skyline.copy()
    night()
    skyline.save(OUT.with_name("lincoln-night.png"), transparency=0, optimize=True)
    skyline = daylight
    draw = ImageDraw.Draw(skyline)
    sunlight()
    skyline.save(OUT, transparency=0, optimize=True)
