#!/usr/bin/env python3
"""Draw the talking heads on derekbreden.com/transcripts. Run with Python 3 and Pillow.

Derek is the one from the front-page room. The robot shares his grid, palette and outline.
Each file is a strip: mouth closed, then open. The small pair is one chart mark each.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw

import studio
from studio import CHEEKS, HEAD, BROWS, LOOK, MOUTH_CLOSED, INK

OUT = Path(__file__).resolve().parents[2] / "site" / "transcripts"
SIZE = (50, 52)
SMALL = (26, 24)

# Shared palette for the tool sprites sitting beneath the talking heads (all 52px tall).
C = {
    "ink": "#" + INK,
    "gold": "#f7d917",
    "gold_l": "#fff4cf",
    "gold_s": "#df9716",
    "orange": "#ff6037",
    "red": "#e03c28",
    "red_b": "#ff5a3c",
    "rob_a": "#7cbae1",
    "rob_d": "#2776b6",
    "rob_n": "#155188",
    "rob_v": "#152f47",
    "scr_x": "#0d2135",
    "cyan": "#99e9f6",
    "ivory": "#fff4cf",
    "white": "#ffffff",
    "green": "#24c47e",
    "green_l": "#87ffab",
    "cam_hi": "#8a94a6",
    "cam_top": "#646d7e",
    "cam_rim": "#566073",
    "cam_mid": "#454c5c",
    "cam_edge": "#3b4252",
    "cam_sh": "#2e3342",
    "cam_dk": "#1f2330",
    "cam_sl": "#c6cbd4",
    "body_hi": "#eef0f2",
    "body_mid": "#cfd5dc",
    "body_sh": "#9aa3ae",
    "body_dk": "#6a7380",
    "copper_hi": "#ffdf9a",
    "copper": "#ec875d",
    "copper_sh": "#bc5e49",
    "brass_hi": "#fff4cf",
    "brass": "#e4b57d",
    "brass_sh": "#a6773c",
}

STEEL = {"o": "99e9f6", "g": "fff4cf", "x": "0d2135"}
studio.DYES.update({key: (*bytes.fromhex(color), 255) for key, color in STEEL.items()})

ROBOT = """
......................rr
.....................rrrr
.....................rrrr
......................rr
......................an
......................an
......................an
.........aaaaaaaaaaaaaaaaaaaaaaaaaaa
.......aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
......naaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
.....nnnddddddddddddddddddddddddddddddd
....nnnnddddddddddddddddddddddddddddddd
....nnnnddddddddddddddddddddddddddddddd
....nnnnddvvvvvvvvvvvvvvvvvvvvvvvvvvvdd
....nnnndvvvvvvvvvvvvvvvvvvvvvvvvvvvvvd
....nnnndvvxxxxxxxxxxxxxxxxxxxxxxxxxvvd
....nnnndvxxxxxxooooxxxxxxxxxooooxxxxvd
....nnnndvxxxxxooooooxxxxxxxooooooxxxvd
..nnnnnndvxxxxxooggooxxxxxxxooggooxxxvd
.nnddnnndvxxxxxooggooxxxxxxxooggooxxxvd
.ndaadnndvxxxxxooooooxxxxxxxooooooxxxvd
.ndaadnndvxxxxxxooooxxxxxxxxxooooxxxxvd
.nnddnnndvxxxxxxxxxxxxxxxxxxxxxxxxxxxvd
..nnnnnndvxxxxxxxxxxxxxxxxxxxxxxxxxxxvd
....nnnndvxxxxxxxxxxxxxxxxxxxxxxxxxxxvd
....nnnndvxxxxxxxxxxxxxxxxxxxxxxxxxxxvd
....nnnndvxxxxxxxxxxxxxxxxxxxxxxxxxxxvd
....nnnndvxxxxxxxxxxxxxxxxxxxxxxxxxxxvd
....nnnndvvxxxxxxxxxxxxxxxxxxxxxxxxxvvd
....nnnndvvvvvvvvvvvvvvvvvvvvvvvvvvvvvd
....nnnnddvvvvvvvvvvvvvvvvvvvvvvvvvvvdd
....nnnnddddddddddddddddddddddddddddddd
.....nnnddddddddddddddddddddddddddddddd
......nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn
.......nnnnnnnnnnnnnnnnnnnnnnnnnnnnnn
.............vvvvvvvvvvvvvvvvvv
.............vvaavaavaavaavaavv
.............vvvvvvvvvvvvvvvvvv
"""
SMILE = "oo..........oo\n.oooooooooooo"
TALK = "oooooooooooooo\noxxxxxxxxxxxxo\noxxxxxxxxxxxxo\n.oooooooooooo"
MOUTH_OPEN = "pppppp\n.pppp"

DEREK_SMALL = """
......hhhtmffffff.......
....hhtttmffllllllff....
...httthmffllwwwwwlff...
..htthhmfflwwwwwwwllff..
.bhthhhmfflllllllllllf..
.bhthhhmfflllllllllllff.
.hhhhhhbmffllllllllllff.
bhhbhhhhbmffllllllllfff.
bhbbbhhbbmfffffffffffff.
bbbbbbbbmffbbbbffffbbbf.
bbbbbbbbfffffffffffffff.
bbbmmmbbfffffwkffffwkff.
.bbfllfbfffffkkffffkkff.
.bbfmffmfffffkkfllfkkff.
..bmsfbmmfccffffllffffc.
...mfmuuuummffffffffffm.
....spuuuuuujjjjjjjjjju.
......psuuuuuujjjjjjju..
........ssuuuuujjjjju...
..........ssuuuuuuuu....
.............sssss......
"""
ROBOT_SMALL = """
...........rr.........
...........rr.........
...........an.........
....aaaaaaaaaaaaaaa...
...naaaaaaaaaaaaaaaa..
..nnddddddddddddddddd.
..nndvvvvvvvvvvvvvvvd.
..nndvxxxxxxxxxxxxxvd.
..nndvxxooxxxxxooxxvd.
.nnndvxxooxxxxxooxxvd.
.nandvxxooxxxxxooxxvd.
.nnndvxxxxxxxxxxxxxvd.
..nndvxxxxxxxxxxxxxvd.
..nndvxxxxxxxxxxxxxvd.
..nndvxxxxxxxxxxxxxvd.
..nndvvvvvvvvvvvvvvvd.
..nnddddddddddddddddd.
...nnnnnnnnnnnnnnnnn..
.......vavavavav......
"""


def outlined(size, *layers):
    head = Image.new("RGBA", size)
    for x, y, pixels in layers:
        studio.stamp(head, x, y, pixels)
    out = Image.new("RGBA", size)
    alpha = head.getchannel("A")
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        out.paste("#" + INK, (dx, dy, size[0] + dx, size[1] + dy), alpha)
    out.alpha_composite(head)
    return out


def strip(name, *frames):
    width, height = frames[0].size
    sheet = Image.new("RGBA", (width * len(frames), height))
    for n, frame in enumerate(frames):
        sheet.paste(frame, (width * n, 0))
    sheet.save(OUT / name, optimize=True)


def derek(mouth):
    x, y = 24, 28
    return outlined(SIZE, (x - 22, y - 21, HEAD), (x, y + 5, CHEEKS), (x + 2, y - 3, BROWS), (x + 5, y + 2, LOOK), mouth(x, y))


def robot(x, y, mouth):
    return outlined(SIZE, (4, 9, ROBOT), (4 + x, 9 + y, mouth))


def outlined_image(body):
    out = Image.new("RGBA", body.size)
    alpha = body.getchannel("A")
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        out.paste("#" + INK, (dx, dy, body.width + dx, body.height + dy), alpha)
    out.alpha_composite(body)
    return out


def canvas(size=SIZE):
    image = Image.new("RGBA", size)
    return image, ImageDraw.Draw(image)


def canon():
    """64x52 3/4 angled Canon EOS R50 V with closed screen, sculpted body/grip, and protruding RF-S lens."""
    im, d = canvas((64, 52))

    # Sculpted right-hand grip flank (left visible side in 3/4 view; rear screen closed flush)
    d.polygon([(5, 13), (19, 17), (19, 44), (5, 39)], fill=C["cam_edge"])
    d.line([(5, 14), (5, 38)], fill=C["cam_rim"])
    d.line([(6, 15), (6, 38)], fill=C["cam_top"])
    d.line([(6, 39), (18, 43)], fill=C["cam_rim"])
    d.line([(8, 16), (8, 38)], fill=C["cam_dk"])
    d.line([(9, 17), (9, 39)], fill=C["cam_mid"])
    d.polygon([(10, 19), (16, 21), (16, 41), (10, 39)], fill=C["cam_sh"])
    for gy in range(22, 39, 3):
        d.point((12, gy), fill=C["cam_dk"])
        d.point((14, gy + 1), fill=C["cam_dk"])
    d.rectangle([4, 21, 6, 25], fill=C["cam_sl"])
    d.point((5, 23), fill=C["cam_dk"])

    # Flat-top cinema deck (R50 V has no EVF hump)
    d.polygon([(5, 13), (27, 7), (44, 12), (19, 17)], fill=C["cam_top"])
    d.line([(6, 13), (27, 7)], fill=C["cam_sl"])
    d.line([(27, 7), (43, 12)], fill=C["cam_hi"])
    d.polygon([(20, 9), (30, 6), (36, 8), (26, 11)], fill=C["cam_sl"])
    d.polygon([(22, 9), (29, 7), (33, 8), (26, 10)], fill=C["cam_dk"])
    d.line([(21, 9), (30, 6)], fill=C["white"])
    for mx in (32, 34, 36):
        d.point((mx, 10), fill=C["cam_dk"])
        d.point((mx + 1, 11), fill=C["cam_dk"])
    d.rounded_rectangle([8, 10, 15, 14], radius=1, fill=C["cam_mid"])
    d.line([9, 10, 14, 10], fill=C["cam_sl"])
    d.line([9, 13, 14, 13], fill=C["cam_dk"])
    d.ellipse([16, 11, 21, 15], fill=C["cam_sl"])
    d.ellipse([17, 12, 20, 14], fill=C["red_b"])
    d.point((18, 12), fill=C["ivory"])

    # Front body face + contoured front grip + front red REC button
    d.polygon([(19, 17), (44, 12), (44, 39), (19, 44)], fill=C["cam_mid"])
    d.line([(20, 17), (43, 12)], fill=C["cam_hi"])
    d.polygon([(19, 37), (44, 32), (44, 39), (19, 44)], fill=C["cam_edge"])
    d.line([(20, 43), (43, 38)], fill=C["cam_rim"])
    d.line([(44, 13), (44, 38)], fill=C["cam_rim"])
    d.polygon([(16, 18), (24, 17), (24, 44), (16, 43)], fill=C["cam_sh"])
    d.line([(16, 19), (16, 42)], fill=C["cam_rim"])
    d.line([(17, 19), (17, 42)], fill=C["cam_top"])
    d.line([(18, 19), (18, 42)], fill=C["cam_hi"])
    d.line([(17, 43), (23, 44)], fill=C["cam_rim"])
    for gy in range(21, 31, 3):
        d.point((20, gy), fill=C["cam_dk"])
        d.point((22, gy + 1), fill=C["cam_dk"])
    d.ellipse([17, 32, 23, 38], fill=C["cam_sl"])
    d.ellipse([18, 33, 22, 37], fill=C["red_b"])
    d.point((19, 34), fill=C["ivory"])

    # Front red tally lamp + Canon white badge
    d.rectangle([26, 17, 28, 19], fill=C["red_b"])
    d.point((26, 17), fill=C["ivory"])
    d.line([(32, 16), (39, 14)], fill=C["white"])
    d.point((34, 15), fill=C["cam_mid"])
    d.point((37, 15), fill=C["cam_mid"])

    # Protruding RF-S 14-30mm cylindrical lens barrel extending forward-right
    d.ellipse([26, 18, 43, 42], fill=C["cam_sl"])
    d.ellipse([27, 19, 43, 41], fill=C["cam_dk"])
    d.polygon([(33, 18), (54, 20), (54, 43), (33, 42)], fill=C["cam_edge"])
    d.polygon([(34, 18), (53, 20), (53, 25), (34, 23)], fill=C["cam_top"])
    d.line([(34, 19), (53, 21)], fill=C["cam_hi"])
    d.line([(36, 18), (52, 20)], fill=C["cam_sl"])
    d.line([(34, 42), (53, 43)], fill=C["cam_rim"])
    for gx in (35, 37, 39, 41, 43):
        d.line([(gx, 20), (gx, 41)], fill=C["cam_dk"])
        d.line([(gx + 1, 20), (gx + 1, 26)], fill=C["cam_hi"])
        d.line([(gx + 1, 27), (gx + 1, 39)], fill=C["cam_mid"])

    # Continuous curved Canon red ring just behind the front lens bezel
    d.arc([45, 20, 58, 43], 95, 265, fill=C["red"], width=2)
    d.arc([45, 20, 58, 43], 185, 262, fill=C["red_b"], width=2)
    d.arc([45, 20, 58, 43], 215, 255, fill=C["orange"], width=1)

    # Front lens rim and multi-coated glass
    d.ellipse([48, 20, 61, 43], fill=C["cam_rim"])
    d.ellipse([49, 21, 60, 42], fill=C["cam_dk"])
    d.arc([48, 20, 61, 43], 185, 345, fill=C["cam_sl"])
    d.ellipse([50, 22, 59, 41], fill=C["scr_x"])
    d.ellipse([51, 24, 58, 39], fill=C["rob_v"])
    d.ellipse([52, 26, 57, 37], fill=C["scr_x"])
    d.arc([51, 23, 58, 40], 195, 295, fill=C["rob_d"], width=2)
    d.arc([51, 24, 58, 39], 205, 278, fill=C["cyan"], width=1)
    d.rectangle([52, 25, 53, 28], fill=C["white"])
    d.point((54, 25), fill=C["ivory"])
    d.point((56, 36), fill=C["rob_a"])
    d.point((55, 37), fill=C["rob_d"])
    return outlined_image(im)


def phone():
    """32x52 iPhone with Dynamic Island, blue/gold chat bubbles, and voice button."""
    im, d = canvas((32, 52))
    ox = -9
    d.rectangle([11 + ox, 13, 12 + ox, 16], fill=C["cam_hi"])
    d.rectangle([11 + ox, 18, 12 + ox, 22], fill=C["cam_hi"])
    d.rectangle([37 + ox, 16, 38 + ox, 22], fill=C["cam_top"])
    d.rounded_rectangle([12 + ox, 4, 37 + ox, 47], radius=5, fill=C["cam_mid"])
    d.line([16 + ox, 4, 33 + ox, 4], fill=C["cam_sl"])
    d.line([13 + ox, 7, 13 + ox, 43], fill=C["cam_hi"])
    d.line([16 + ox, 47, 33 + ox, 47], fill=C["cam_rim"])
    d.line([36 + ox, 7, 36 + ox, 43], fill=C["cam_rim"])
    d.rounded_rectangle([14 + ox, 6, 35 + ox, 45], radius=4, fill=C["cam_dk"])
    d.rounded_rectangle([15 + ox, 7, 34 + ox, 44], radius=3, fill=C["scr_x"])
    d.rectangle([16 + ox, 8, 33 + ox, 21], fill=C["rob_v"])
    d.rounded_rectangle([20 + ox, 8, 29 + ox, 10], radius=1, fill=C["ink"])
    d.point((27 + ox, 9), fill=C["rob_d"])
    d.rounded_rectangle([17 + ox, 14, 31 + ox, 21], radius=2, fill=C["rob_d"])
    d.line([18 + ox, 14, 30 + ox, 14], fill=C["rob_a"])
    d.line([19 + ox, 16, 28 + ox, 16], fill=C["cyan"])
    d.line([19 + ox, 19, 25 + ox, 19], fill=C["cyan"])
    d.rounded_rectangle([20 + ox, 24, 32 + ox, 30], radius=2, fill=C["gold"])
    d.line([21 + ox, 24, 31 + ox, 24], fill=C["gold_l"])
    d.line([22 + ox, 27, 29 + ox, 27], fill=C["ink"])
    d.rounded_rectangle([17 + ox, 34, 28 + ox, 39], radius=2, fill=C["cam_mid"])
    d.ellipse([29 + ox, 34, 33 + ox, 39], fill=C["orange"])
    d.point((31 + ox, 36), fill=C["ivory"])
    d.line([16 + ox, 10, 19 + ox, 7], fill=C["rob_a"])
    d.line([21 + ox, 42, 28 + ox, 42], fill=C["cam_sl"])
    return outlined_image(im)


def welder():
    """48x52 XLaserlab X1 Pro (SUP29F-XH) handheld laser welding gun pitched nose-down (holstered pose)."""
    angle = math.radians(75)
    ca, sa = math.cos(angle), math.sin(angle)

    def raw_pt(x, y):
        fx = 65 - x
        return (fx * ca + y * sa, -fx * sa + y * ca)

    bounds = [
        raw_pt(x, y)
        for x, y in (
            (11, 41), (23, 41), (20, 49), (8, 49),
            (15, 22), (27, 21), (24, 38), (11, 38),
            (3, 14), (37, 10), (39, 22), (5, 25),
            (24, 8), (28, 8), (55, 9), (61, 8), (63, 9), (62, 13), (56, 16),
            (61, 16), (58, 18), (51, 24), (46, 28),
        )
    ]
    min_x, max_x = min(p[0] for p in bounds), max(p[0] for p in bounds)
    min_y, max_y = min(p[1] for p in bounds), max(p[1] for p in bounds)
    span_x, span_y = max_x - min_x, max_y - min_y
    scale = min(47.0 / span_y, 58.0 / span_x)
    w, h = 48, 52
    ox = (w - span_x * scale) / 2 - min_x * scale
    oy = (h - span_y * scale) / 2 - min_y * scale

    def T(poly):
        return [(round(raw_pt(x, y)[0] * scale + ox), round(raw_pt(x, y)[1] * scale + oy)) for x, y in poly]

    def P(x, y):
        rx, ry = raw_pt(x, y)
        return (round(rx * scale + ox), round(ry * scale + oy))

    im, d = canvas((w, h))

    # Matte-charcoal strain-relief boot with lighter slate perimeter so it stays crisp on dark cards
    d.polygon(T([(11, 41), (23, 41), (20, 49), (8, 49)]), fill=C["cam_edge"])
    d.polygon(T([(11, 38), (24, 38), (23, 42), (10, 42)]), fill=C["cam_top"])
    d.line(T([(11, 38), (23, 38)]), fill=C["cam_hi"])
    d.line(T([(11, 42), (22, 42)]), fill=C["cam_dk"])
    d.line(T([(10, 42), (8, 48)]), fill=C["cam_hi"])
    d.line(T([(11, 43), (10, 48)]), fill=C["cam_rim"])
    d.line(T([(23, 42), (20, 48)]), fill=C["cam_rim"])
    d.line(T([(9, 49), (19, 49)]), fill=C["cam_rim"])

    # Raised light-grey pistol grip + trigger + status LEDs
    d.polygon(T([(15, 22), (27, 21), (24, 38), (11, 38)]), fill=C["body_mid"])
    d.polygon(T([(15, 22), (19, 22), (15, 38), (11, 38)]), fill=C["body_hi"])
    d.line(T([(15, 22), (11, 37)]), fill=C["white"])
    d.polygon(T([(23, 21), (27, 21), (24, 38), (20, 38)]), fill=C["body_sh"])
    d.line(T([(27, 22), (24, 37)]), fill=C["body_dk"])
    d.line(T([(26, 25), (25, 32)]), fill=C["cam_dk"])
    d.polygon(T([(27, 25), (30, 25), (29, 32), (25, 32)]), fill=C["body_hi"])
    d.line(T([(27, 25), (30, 25)]), fill=C["white"])
    d.line(T([(26, 32), (29, 32)]), fill=C["body_dk"])
    for i, ly in enumerate((24, 27, 30)):
        d.point(P(20 - i // 2, ly), fill=C["rob_d"])
        d.point(P(21 - i // 2, ly), fill=C["body_dk"])

    # Boxy overhanging laser head housing
    d.polygon(T([(3, 14), (37, 10), (39, 22), (5, 25)]), fill=C["body_mid"])
    d.polygon(T([(3, 14), (37, 10), (37, 14), (4, 18)]), fill=C["body_hi"])
    d.line(T([(4, 14), (36, 10)]), fill=C["white"])
    d.polygon(T([(5, 22), (38, 19), (39, 22), (5, 25)]), fill=C["body_sh"])
    d.line(T([(5, 24), (38, 21)]), fill=C["body_dk"])
    d.polygon(T([(3, 14), (7, 14), (8, 24), (5, 25)]), fill=C["body_sh"])
    d.line(T([(4, 15), (5, 23)]), fill=C["body_hi"])
    d.line(T([(16, 16), (33, 13)]), fill=C["body_dk"])
    d.line(T([(16, 17), (33, 14)]), fill=C["white"])
    for mx in (9, 11, 13):
        d.point(P(mx, 18), fill=C["cam_mid"])
    d.polygon(T([(24, 8), (28, 8), (28, 11), (24, 11)]), fill=C["body_sh"])
    d.line(T([(24, 8), (28, 8)]), fill=C["white"])

    # Wide knurled focusing collar + stepped stainless barrel + tapered copper nozzle
    d.polygon(T([(37, 10), (43, 9), (45, 21), (39, 22)]), fill=C["body_dk"])
    d.line(T([(38, 10), (43, 9)]), fill=C["body_hi"])
    for ky in range(11, 21, 2):
        d.line(T([(38, ky), (43, ky - 1)]), fill=C["body_mid"])
    d.polygon(T([(43, 11), (55, 9), (56, 17), (44, 19)]), fill=C["body_sh"])
    d.polygon(T([(43, 11), (55, 9), (55, 12), (43, 14)]), fill=C["body_hi"])
    d.line(T([(44, 11), (54, 9)]), fill=C["white"])
    d.line(T([(45, 18), (55, 16)]), fill=C["body_dk"])
    d.line(T([(49, 10), (50, 17)]), fill=C["body_dk"])
    d.line(T([(50, 10), (51, 17)]), fill=C["white"])
    d.polygon(T([(55, 9), (61, 8), (62, 13), (56, 16)]), fill=C["copper"])
    d.line(T([(55, 9), (61, 8)]), fill=C["copper_hi"])
    d.line(T([(55, 10), (60, 9)]), fill=C["copper_hi"])
    d.line(T([(56, 15), (61, 13)]), fill=C["copper_sh"])

    # Connected crisp laser-weld glint right at the copper tip
    tx, ty = P(62, 9)
    d.rectangle([tx - 1, ty - 1, tx + 1, ty + 1], fill=C["cyan"])
    d.point((tx, ty), fill=C["white"])
    d.point((tx + 1, ty - 1), fill=C["gold_l"])

    # Articulated grey wire-feeder arm + brass feeder tip parallel underneath
    d.polygon(T([(34, 22), (41, 21), (42, 26), (35, 27)]), fill=C["body_sh"])
    d.line(T([(35, 22), (40, 21)]), fill=C["body_hi"])
    d.polygon(T([(40, 23), (50, 20), (51, 24), (41, 27)]), fill=C["body_mid"])
    d.line(T([(40, 23), (50, 20)]), fill=C["white"])
    d.polygon(T([(49, 20), (57, 16), (59, 19), (51, 24)]), fill=C["brass"])
    d.line(T([(49, 20), (57, 16)]), fill=C["brass_hi"])
    d.line(T([(51, 23), (58, 19)]), fill=C["brass_sh"])
    d.polygon(T([(57, 16), (60, 14), (61, 16), (58, 18)]), fill=C["brass_hi"])
    d.polygon(T([(45, 25), (50, 22), (51, 25), (46, 28)]), fill=C["body_sh"])
    return outlined_image(im)


def laptop():
    """Silver MacBook glowing with split-pane code/terminal."""
    im, d = canvas()
    d.rounded_rectangle([7, 7, 42, 32], radius=3, fill=C["cam_sl"])
    d.line([9, 7, 40, 7], fill=C["white"])
    d.line([42, 9, 42, 30], fill=C["cam_top"])
    d.rounded_rectangle([9, 9, 40, 30], radius=2, fill=C["cam_dk"])
    d.rectangle([10, 10, 39, 29], fill=C["scr_x"])
    d.point((24, 9), fill=C["rob_a"])
    d.point((25, 9), fill=C["green"])
    d.rectangle([10, 10, 15, 29], fill=C["rob_v"])
    for y in (13, 16, 19, 22):
        d.line([11, y, 14, y], fill=C["rob_d"])
    d.line([18, 13, 20, 15], fill=C["green_l"])
    d.line([18, 17, 20, 15], fill=C["green"])
    d.rectangle([22, 16, 26, 17], fill=C["cyan"])
    d.rectangle([18, 20, 29, 21], fill=C["rob_a"])
    d.rectangle([31, 20, 37, 21], fill=C["gold"])
    d.rectangle([18, 23, 25, 24], fill=C["orange"])
    d.rectangle([27, 23, 35, 24], fill=C["rob_d"])
    d.rectangle([18, 26, 33, 27], fill=C["green"])
    d.rectangle([13, 31, 36, 32], fill=C["cam_dk"])
    d.polygon([(7, 32), (42, 32), (47, 41), (2, 41)], fill=C["cam_sl"])
    d.line([8, 32, 41, 32], fill=C["white"])
    d.polygon([(10, 33), (39, 33), (42, 38), (7, 38)], fill=C["cam_dk"])
    for ky in (34, 36):
        for kx in range(10, 39, 4):
            d.line([kx, ky, kx + 2, ky], fill=C["cam_top"])
    d.polygon([(20, 39), (29, 39), (30, 40), (19, 40)], fill=C["cam_hi"])
    d.rectangle([2, 41, 47, 44], fill=C["cam_top"])
    d.line([3, 41, 46, 41], fill=C["white"])
    d.line([3, 44, 46, 44], fill=C["cam_sh"])
    d.rectangle([21, 41, 28, 42], fill=C["cam_mid"])
    return outlined_image(im)


def agents():
    """Trio of mini matching robots representing subagents and peer agents."""
    im, d = canvas()

    def mini(x, y, big=False):
        w, h = (22, 18) if big else (18, 15)
        mx = x + w // 2
        d.line([mx, y - 4, mx, y], fill=C["rob_a"])
        d.rectangle([mx - 1, y - 6, mx + 1, y - 4], fill=C["red_b"])
        d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=C["rob_d"])
        d.line([x + 2, y, x + w - 2, y], fill=C["rob_a"])
        d.rectangle([x + 1, y + h - 2, x + w - 1, y + h], fill=C["rob_n"])
        d.rounded_rectangle([x + 3, y + 3, x + w - 3, y + h - 3], radius=2, fill=C["scr_x"])
        ey = y + (6 if big else 5)
        d.rectangle([x + 5, ey, x + 7, ey + 2], fill=C["cyan"])
        d.rectangle([x + w - 7, ey, x + w - 5, ey + 2], fill=C["cyan"])
        d.point((x + 6, ey + 1), fill=C["ivory"])
        d.point((x + w - 6, ey + 1), fill=C["ivory"])
        sy = y + h - 5
        d.line([x + 7, sy, x + w - 7, sy], fill=C["cyan"])

    mini(4, 12)
    mini(27, 12)
    mini(14, 26, big=True)
    return outlined_image(im)


def terminal():
    """Steel-blue terminal window with glowing green prompt."""
    im, d = canvas()
    d.rounded_rectangle([3, 8, 46, 43], radius=4, fill=C["rob_d"])
    d.line([6, 8, 43, 8], fill=C["rob_a"])
    d.line([5, 9, 44, 9], fill=C["rob_a"])
    d.rectangle([3, 12, 5, 40], fill=C["rob_n"])
    d.rectangle([4, 40, 45, 43], fill=C["rob_n"])
    d.line([6, 43, 43, 43], fill=C["rob_v"])
    d.rectangle([6, 11, 43, 15], fill=C["rob_v"])
    d.rectangle([8, 12, 10, 14], fill=C["red_b"])
    d.rectangle([12, 12, 14, 14], fill=C["gold"])
    d.rectangle([16, 12, 18, 14], fill=C["green"])
    d.line([24, 13, 38, 13], fill=C["rob_d"])
    d.rectangle([6, 16, 43, 39], fill=C["scr_x"])
    d.line([6, 16, 43, 16], fill=C["ink"])
    for i in range(5):
        d.rectangle([10 + i, 20 + i, 12 + i, 21 + i], fill=C["green_l"] if i < 2 else C["green"])
        d.rectangle([10 + i, 28 - i, 12 + i, 29 - i], fill=C["green"])
    d.rectangle([19, 28, 26, 30], fill=C["cyan"])
    d.line([19, 28, 26, 28], fill=C["ivory"])
    d.rectangle([10, 34, 22, 35], fill=C["rob_d"])
    d.rectangle([25, 34, 34, 35], fill=C["rob_a"])
    d.rectangle([36, 34, 40, 35], fill=C["rob_n"])
    d.rectangle([15, 44, 34, 47], fill=C["rob_v"])
    for x in (17, 21, 25, 29):
        d.rectangle([x, 45, x + 2, 46], fill=C["rob_a"])
    return outlined_image(im)


if __name__ == "__main__":
    strip("derek.png", derek(lambda x, y: (x + 10, y + 12, MOUTH_CLOSED)), derek(lambda x, y: (x + 11, y + 12, MOUTH_OPEN)))
    strip("robot.png", robot(16, 25, SMILE), robot(16, 24, TALK))
    strip("derek-small.png",
        outlined(SMALL, (1, 2, DEREK_SMALL), (15, 18, "bbbbb")),
        outlined(SMALL, (1, 2, DEREK_SMALL), (15, 18, "ppppp\n.ppp")))
    strip("robot-small.png",
        outlined(SMALL, (2, 3, ROBOT_SMALL), (11, 15, "o.....o\n.ooooo")),
        outlined(SMALL, (2, 3, ROBOT_SMALL), (11, 14, "ooooooo\noxxxxxo\nooooooo")))
    for name, fn in (
        ("canon.png", canon),
        ("phone.png", phone),
        ("welder.png", welder),
        ("laptop.png", laptop),
        ("agents.png", agents),
        ("terminal.png", terminal),
    ):
        fn().save(OUT / name, optimize=True)
