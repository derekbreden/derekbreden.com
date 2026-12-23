#!/usr/bin/env python3
"""Draw the talking heads on derekbreden.com/transcripts. Run with Python 3 and Pillow.

Derek is the one from the front-page room. The robot shares his grid, palette and outline.
Each file is a strip: mouth closed, then open. The small pair is one chart mark each.
"""

from pathlib import Path

from PIL import Image, ImageDraw

import studio
from studio import CHEEKS, HEAD, BROWS, LOOK, MOUTH_CLOSED, INK

OUT = Path(__file__).resolve().parents[2] / "site" / "transcripts"
SIZE = (50, 52)
SMALL = (26, 24)

# Shared palette for the 50x52 tool sprites sitting beneath the talking heads.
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
    "cam_mid": "#454c5c",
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


def canvas():
    image = Image.new("RGBA", SIZE)
    return image, ImageDraw.Draw(image)


def canon():
    """3/4 angled Canon EOS R50 V showing body depth, flip-out LCD, and protruding RF-S lens."""
    im, d = canvas()
    # Flip-out vari-angle screen hinged off the left rear
    d.polygon([(3, 21), (10, 18), (10, 34), (3, 36)], fill=C["cam_top"])
    d.polygon([(4, 22), (9, 20), (9, 33), (4, 35)], fill=C["scr_x"])
    d.polygon([(5, 23), (8, 21), (8, 32), (5, 34)], fill=C["cyan"])
    d.polygon([(5, 28), (8, 27), (8, 32), (5, 34)], fill=C["rob_d"])
    d.line([(5, 23), (8, 21)], fill=C["ivory"])

    # Flat-top cinema body in 3/4 view
    d.polygon([(10, 14), (26, 10), (37, 15), (21, 19)], fill=C["cam_top"])
    d.line([(11, 14), (26, 10), (36, 15)], fill=C["cam_hi"])
    d.polygon([(10, 14), (21, 19), (21, 41), (10, 36)], fill=C["cam_sh"])
    d.line([(11, 15), (11, 35)], fill=C["cam_mid"])
    d.rectangle([13, 24, 16, 29], fill=C["cam_dk"])
    d.line([14, 24, 15, 24], fill=C["cam_hi"])

    # Front body face + contoured right-side grip + front red REC button
    d.polygon([(21, 19), (37, 15), (37, 37), (21, 41)], fill=C["cam_mid"])
    d.line([(22, 19), (36, 15)], fill=C["cam_hi"])
    d.polygon([(21, 36), (37, 32), (37, 37), (21, 41)], fill=C["cam_sh"])
    d.line([(22, 41), (36, 37)], fill=C["cam_dk"])
    d.polygon([(18, 20), (24, 19), (24, 41), (18, 40)], fill=C["cam_dk"])
    d.line([(19, 21), (19, 39)], fill=C["cam_mid"])
    d.line([(20, 21), (20, 38)], fill=C["cam_top"])
    d.ellipse([19, 31, 23, 35], fill=C["cam_sl"])
    d.ellipse([20, 32, 22, 34], fill=C["red_b"])

    # Top deck: hot shoe/mic grill, mode dial, red top REC button
    d.polygon([(20, 11), (27, 9), (31, 11), (24, 13)], fill=C["cam_sl"])
    d.polygon([(22, 11), (26, 10), (29, 11), (25, 12)], fill=C["cam_dk"])
    d.line([(21, 11), (27, 9)], fill=C["white"])
    d.rounded_rectangle([13, 12, 18, 15], radius=1, fill=C["cam_mid"])
    d.line([14, 12, 17, 12], fill=C["cam_hi"])
    d.ellipse([18, 13, 22, 16], fill=C["cam_sl"])
    d.rectangle([19, 13, 21, 15], fill=C["red_b"])
    d.point((19, 13), fill=C["ivory"])

    # Front glowing red tally lamp + white Canon badge pixels
    d.rectangle([24, 19, 26, 21], fill=C["red_b"])
    d.point((25, 20), fill=C["ivory"])
    for x in (29, 31, 33, 35):
        d.point((x, 18 - (x - 29) // 4), fill=C["white"])

    # Protruding RF-S 14-30mm cylindrical lens barrel extending forward-right
    d.ellipse([24, 19, 38, 38], fill=C["cam_sl"])
    d.ellipse([25, 20, 38, 37], fill=C["cam_dk"])
    d.polygon([(29, 19), (42, 21), (42, 40), (29, 38)], fill=C["cam_sh"])
    d.polygon([(30, 20), (42, 22), (42, 26), (30, 24)], fill=C["cam_top"])
    d.line([(30, 21), (41, 23)], fill=C["cam_hi"])
    d.line([(31, 20), (40, 22)], fill=C["cam_sl"])
    for gx in (32, 34, 36):
        d.line([(gx, 21), (gx, 38)], fill=C["cam_dk"])
        d.line([(gx + 1, 21), (gx + 1, 26)], fill=C["cam_hi"])
    d.arc([35, 21, 45, 40], 250, 110, fill=C["red"], width=2)
    d.arc([35, 21, 45, 40], 255, 345, fill=C["red_b"], width=1)

    # Recessed front lens rim and multi-coated glass
    d.ellipse([37, 21, 47, 40], fill=C["cam_dk"])
    d.arc([37, 21, 47, 40], 190, 340, fill=C["cam_hi"])
    d.ellipse([38, 22, 46, 39], fill=C["scr_x"])
    d.ellipse([39, 24, 45, 37], fill=C["rob_v"])
    d.ellipse([40, 26, 44, 35], fill=C["scr_x"])
    d.arc([39, 23, 45, 38], 195, 290, fill=C["rob_d"], width=2)
    d.arc([39, 24, 45, 37], 205, 275, fill=C["cyan"], width=1)
    d.rectangle([40, 25, 41, 27], fill=C["white"])
    d.point((42, 25), fill=C["ivory"])
    d.point((44, 34), fill=C["rob_a"])
    return outlined_image(im)


def phone():
    """iPhone with Dynamic Island, blue/gold chat bubbles, and voice button."""
    im, d = canvas()
    d.rectangle([11, 13, 12, 16], fill=C["cam_hi"])
    d.rectangle([11, 18, 12, 22], fill=C["cam_hi"])
    d.rectangle([37, 16, 38, 22], fill=C["cam_top"])
    d.rounded_rectangle([12, 4, 37, 47], radius=5, fill=C["cam_mid"])
    d.line([16, 4, 33, 4], fill=C["cam_sl"])
    d.line([13, 7, 13, 43], fill=C["cam_hi"])
    d.line([16, 47, 33, 47], fill=C["cam_dk"])
    d.line([36, 7, 36, 43], fill=C["cam_sh"])
    d.rounded_rectangle([14, 6, 35, 45], radius=4, fill=C["cam_dk"])
    d.rounded_rectangle([15, 7, 34, 44], radius=3, fill=C["scr_x"])
    d.rectangle([16, 8, 33, 21], fill=C["rob_v"])
    d.rounded_rectangle([20, 8, 29, 10], radius=1, fill=C["ink"])
    d.point((27, 9), fill=C["rob_d"])
    d.rounded_rectangle([17, 14, 31, 21], radius=2, fill=C["rob_d"])
    d.line([18, 14, 30, 14], fill=C["rob_a"])
    d.line([19, 16, 28, 16], fill=C["cyan"])
    d.line([19, 19, 25, 19], fill=C["cyan"])
    d.rounded_rectangle([20, 24, 32, 30], radius=2, fill=C["gold"])
    d.line([21, 24, 31, 24], fill=C["gold_l"])
    d.line([22, 27, 29, 27], fill=C["ink"])
    d.rounded_rectangle([17, 34, 28, 39], radius=2, fill=C["cam_mid"])
    d.ellipse([29, 34, 33, 39], fill=C["orange"])
    d.point((31, 36), fill=C["ivory"])
    d.line([16, 10, 19, 7], fill=C["rob_a"])
    d.line([21, 42, 28, 42], fill=C["cam_sl"])
    return outlined_image(im)


def welder():
    """XLaserlab X1 Pro (SUP29F-XH) handheld laser welding gun with copper nozzle and brass wire feeder."""
    im, d = canvas()
    # Matte-black strain-relief boot
    d.polygon([(3, 42), (10, 36), (17, 42), (11, 48), (4, 47)], fill=C["cam_dk"])
    d.polygon([(4, 42), (10, 37), (13, 40), (7, 45)], fill=C["cam_sh"])
    d.line([(5, 42), (10, 37)], fill=C["cam_top"])

    # Angled light-grey pistol grip + trigger + status LEDs
    d.polygon([(9, 36), (18, 25), (26, 30), (16, 42)], fill=C["body_mid"])
    d.polygon([(9, 36), (18, 25), (21, 27), (12, 38)], fill=C["body_hi"])
    d.polygon([(14, 39), (23, 28), (26, 30), (16, 42)], fill=C["body_sh"])
    d.polygon([(19, 35), (22, 31), (24, 33), (21, 36)], fill=C["body_hi"])
    d.point((21, 33), fill=C["white"])
    for sx, sy in ((16, 30), (18, 28)):
        d.point((sx, sy), fill=C["rob_d"])

    # Boxy laser head housing
    d.polygon([(7, 23), (28, 12), (33, 21), (13, 32)], fill=C["body_mid"])
    d.polygon([(7, 23), (28, 12), (30, 15), (9, 26)], fill=C["body_hi"])
    d.line([(8, 23), (28, 12)], fill=C["white"])
    d.polygon([(11, 29), (31, 18), (33, 21), (13, 32)], fill=C["body_sh"])
    d.line([(15, 22), (24, 17)], fill=C["body_dk"])
    d.line([(11, 24), (14, 22)], fill=C["cam_dk"])
    d.rectangle([24, 10, 27, 12], fill=C["body_sh"])
    d.line([24, 10, 27, 10], fill=C["white"])

    # Knurled focusing collar + stainless barrel + tapered copper nozzle
    d.polygon([(29, 12), (33, 10), (37, 18), (33, 20)], fill=C["body_dk"])
    d.line([(30, 12), (33, 10)], fill=C["body_hi"])
    for ky in range(12, 19, 2):
        d.line([(30 + (ky - 12) // 2, ky), (33 + (ky - 12) // 2, ky - 1)], fill=C["body_mid"])
    d.polygon([(33, 11), (41, 7), (43, 12), (35, 16)], fill=C["body_sh"])
    d.line([(33, 11), (41, 7)], fill=C["white"])
    d.line([(34, 12), (41, 8)], fill=C["body_hi"])
    d.polygon([(40, 7), (45, 5), (46, 8), (42, 12)], fill=C["copper"])
    d.line([(40, 7), (45, 5)], fill=C["copper_hi"])
    d.line([(42, 11), (46, 8)], fill=C["copper_sh"])

    # Connected crisp laser-weld glint right at the copper tip (no detached outline specks)
    d.rectangle([45, 4, 47, 6], fill=C["cyan"])
    d.point((46, 5), fill=C["white"])
    d.point((45, 4), fill=C["gold_l"])

    # Hinged grey arm + brass wire-feeder tip running parallel underneath
    d.polygon([(27, 23), (36, 18), (37, 21), (28, 26)], fill=C["body_sh"])
    d.line([(27, 23), (36, 18)], fill=C["body_hi"])
    d.point((31, 22), fill=C["cam_dk"])
    d.polygon([(35, 17), (43, 13), (45, 16), (37, 20)], fill=C["brass"])
    d.line([(35, 17), (43, 13)], fill=C["brass_hi"])
    d.line([(37, 19), (44, 16)], fill=C["brass_sh"])
    d.line([(35, 20), (26, 26), (22, 32)], fill=C["body_sh"], width=2)
    d.line([(35, 19), (26, 25)], fill=C["body_hi"])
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
