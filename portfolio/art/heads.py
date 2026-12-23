#!/usr/bin/env python3
"""Draw the talking heads on derekbreden.com/transcripts. Run with Python 3 and Pillow.

Derek is the one from the front-page room. The robot shares his grid, palette and outline.
Each file is a strip: mouth closed, then open. The small pair is one chart mark each.
"""

from pathlib import Path

from PIL import Image

import studio
from studio import CHEEKS, HEAD, BROWS, LOOK, MOUTH_CLOSED, INK

OUT = Path(__file__).resolve().parents[2] / "site" / "transcripts"
SIZE = (50, 52)
SMALL = (26, 24)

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


if __name__ == "__main__":
    strip("derek.png", derek(lambda x, y: (x + 10, y + 12, MOUTH_CLOSED)), derek(lambda x, y: (x + 11, y + 12, MOUTH_OPEN)))
    strip("robot.png", robot(16, 25, SMILE), robot(16, 24, TALK))
    strip("derek-small.png",
        outlined(SMALL, (1, 2, DEREK_SMALL), (15, 18, "bbbbb")),
        outlined(SMALL, (1, 2, DEREK_SMALL), (15, 18, "ppppp\n.ppp")))
    strip("robot-small.png",
        outlined(SMALL, (2, 3, ROBOT_SMALL), (11, 15, "o.....o\n.ooooo")),
        outlined(SMALL, (2, 3, ROBOT_SMALL), (11, 14, "ooooooo\noxxxxxo\nooooooo")))
