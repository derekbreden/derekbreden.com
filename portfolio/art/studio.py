#!/usr/bin/env python3
"""Draw the two rooms on the front page. Run with Python 3 and Pillow.

One pixel grid, a light from the left and a two-across, one-up projection.
Rigid objects move in whole pixels. Jointed gestures use a strip of poses.
"""

import base64
from io import BytesIO
from math import cos, radians, sin
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw


OUT = Path(__file__).resolve().parents[2] / "site" / "art"
SIZE = (288, 196)
CYCLE = 24
ALERT, TRY = 4720, 7800
# Milliseconds from the first word.
OFF, ON, ANSWER = 3600, 5200, 5640
RESUME = TRY + ANSWER
BUILD = (CYCLE*1000 - (RESUME - ALERT)) // 2
INK = "211d1c"
STEEL = "484442"
RED = "e03c28"
ORANGE = "ff7c39"
BLUE = "2476b4"
MINT = "99e9f6"
IVORY = "fff4cf"
SKIN = "ffbc82"
BLUSH = "ee8659"

# One spool, from the model on the screen to the print on camera.
PRINT_LIGHT = "ffad68"
PRINT_TOP = "ff6037"
PRINT_SIDE = "ae271c"
PRINT_BASE = "6e201a"


class Cel:
    """A local pixel grid. Coordinates come in x,y pairs for each stroke."""

    def __init__(self, image, x, y):
        self.image = image
        self.draw = ImageDraw.Draw(image)
        self.x, self.y = x, y

    def points(self, xy):
        return [(self.x + a, self.y + b) for a, b in zip(xy[::2], xy[1::2], strict=True)]

    def polygon(self, fill, *xy, edge=None):
        self.draw.polygon(self.points(xy), "#" + fill, "#" + edge if edge else None)

    def line(self, fill, *xy, w=1):
        self.draw.line(self.points(xy), "#" + fill, w)

    def rect(self, fill, *xy, edge=None):
        self.draw.rectangle(self.points(xy), "#" + fill, "#" + edge if edge else None)

    def oval(self, fill, *xy, edge=None):
        self.draw.ellipse(self.points(xy), "#" + fill, "#" + edge if edge else None)

    def box(self, x, y, left, right, height, top, front, side, edge=INK):
        """Anchor at the nearest bottom corner."""
        a, b = x - left, y - left // 2
        c, d = x + right, y - right // 2
        self.polygon(front, a,b-height, x,y-height, x,y, a,b, edge=edge)
        self.polygon(side, x,y-height, c,d-height, c,d, x,y, edge=edge)
        self.polygon(top, a,b-height, a+right,b-right//2-height, c,d-height, x,y-height, edge=edge)


def indexed(image):
    """Keep every ink color. Use an indexed PNG when it fits without quantizing."""
    colors = image.getcolors(256)
    if not colors or any(color[3] not in (0, 255) for _, color in colors):
        return image
    palette = sorted(colors, reverse=True)
    index = {color: i for i, (_, color) in enumerate(palette)}
    pixels = image.load()
    codes = bytes(index[pixels[x, y]] for y in range(image.height) for x in range(image.width))
    result = Image.frombytes("P", image.size, codes)
    result.putpalette(bytes(v for _, color in palette for v in color[:3]))
    if (0, 0, 0, 0) in index:
        result.info["transparency"] = index[0, 0, 0, 0]
    return result


class Room:
    def __init__(self, name):
        self.name = name
        self.is_loop = name == "loop"
        self.layers = []

    def cel(self, x=0, y=0, motion=None):
        if motion or not self.layers or self.layers[-1][1]:
            self.layers.append(([Image.new("RGBA", SIZE)], motion))
        return Cel(self.layers[-1][0][0], x, y)

    def poses(self, key, seconds, cues, draw):
        """Each cue selects a whole pose, including the hand and anything it carries."""
        poses = sorted(set(cues.values()))
        frames = {pose: i for i,pose in enumerate(poses)}
        images = [Image.new("RGBA", SIZE) for _ in poses]
        for image, pose in zip(images, poses, strict=True):
            draw(image, pose)
        strip = {time: frames[pose] for time,pose in cues.items()}
        self.layers.append((images, (key, seconds, strip)))

    def timed(self, key, cues, draw, start=0):
        """Hold the first pose until the cue sequence starts."""
        times = {0: cues[0]}
        times.update({round((start+ms) / (CYCLE * 10), 4): pose for ms,pose in sorted(cues.items())})
        self.poses(key, CYCLE, times, draw)

    def share(self):
        still = Image.new("RGBA", SIZE)
        for poses, _ in self.layers:
            still.alpha_composite(poses[0])
        still = still.resize((SIZE[0] * 3, SIZE[1] * 3), Image.Resampling.NEAREST)
        social = Image.new("RGB", (1200, 630), "#f7d917")
        social.paste(still, ((1200 - still.width) // 2, (630 - still.height) // 2), still)
        target = OUT.parent / "thumbs" / "studio.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        social.save(target, optimize=True)

    def write(self):
        name = self.name
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" class="studio-art studio-{name}" viewBox="0 0 288 196">']
        style = []
        for poses, motion in self.layers:
            left, top, right, bottom = zip(*(box for pose in poses if (box := pose.getbbox())))
            x, y, r, b = min(left), min(top), max(right), max(bottom)
            w, h = r-x, b-y
            strip = len(poses) > 1
            if strip:
                # A transparent row either side keeps the next pose out of fractional crops.
                h += 2
                y -= 1
                image = Image.new("RGBA", (w, h * len(poses)))
                for i, pose in enumerate(poses):
                    image.paste(pose.crop((x, y, r, y+h)), (0, h*i))
                parts.append(f'<svg x="{x}" y="{y}" width="{w}" height="{h}" overflow="hidden">')
                x = y = 0
            else:
                image = poses[0].crop((x, y, r, b))
            data = BytesIO()
            indexed(image).save(data, "PNG", optimize=True)
            src = base64.b64encode(data.getvalue()).decode()
            cls = ""
            if motion:
                key, seconds, frames = motion
                if strip:
                    frames = ''.join(f'{pct}%{{transform:translateY({-i*h}px)}}' for pct,i in frames.items())
                cls = f' class="cel-{key}"'
                anim = f"studio-{name}-{key}"
                style.append(f'@keyframes {anim}{{{frames}}}')
                style.append(f'.studio-{name} .cel-{key}{{animation:{anim} {seconds}s steps(1,end) infinite}}')
            parts.append(f'<image{cls} x="{x}" y="{y}" width="{w}" height="{image.height}" style="image-rendering:pixelated" href="data:image/png;base64,{src}"/>')
            if strip:
                parts.append('</svg>')
        style.append('@media(prefers-reduced-motion:reduce){.studio-art image{animation:none!important}}')
        parts.insert(1, '<style>' + ''.join(style) + '</style>')
        parts.append('</svg>')
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / f"{name}.svg").write_text('\n'.join(parts) + '\n')


def floor(room):
    c = room.cel()
    rng = Random(2026)
    c.polygon("52280826", 4,122, 143,54, 284,122, 146,193, 136,193)
    c.polygon("46240c3d", 8,120, 143,52, 280,120, 144,191)
    c.box(144,187,136,136,7,"eca858","99522a","603321")
    c.line("d78c55", 10,115, 143,181)
    c.line("c07647", 10,116, 143,182)
    c.line("b56b45", 145,181, 278,115)
    c.line("6e3f33", 10,117, 143,183)
    c.line("ffe08b", 10,113, 143,179)
    oak = ["f5c87e","edaf62","fbc677","f4b769","f7c67d","ffcd88","ebaf65"]
    for i in range(0,136,8):
        a, b = 144-i, 179-i//2
        t = 1
        while t < 135:
            e = min(t+rng.randrange(12 if t == 1 else 38, 76, 2), 135)
            x, y = a+t, b-t//2
            w = e-t
            c.polygon(rng.choice(oak), x-7,y-4, x-1,y-1, x+w-1,y-w//2-1, x+w-7,y-w//2-4)
            c.line("c77a40", x-7,y-4, x+w-7,y-w//2-4, x+w-1,y-w//2-1)
            c.line("ffe39d", x,y-1, x+w-2,y-w//2)
            if w > 12:
                for _ in range(w//10):
                    s = rng.randrange(1, w-8, 2)
                    u = rng.randrange(4, 11, 2)
                    k = rng.choice([2,4])
                    c.line(rng.choice(["e6a463","ffd794","f5bf7c"]), x+s-k,y-s//2-k//2-1, x+s+u-k,y-(s+u)//2-k//2-1)
            t = e
    c.line("fff2b3", 10,112, 144,179, 278,112)
    for i in (18,50,84,116):
        c.line("633936", 144-i,181-i//2, 144-i,185-i//2)
        c.line("4e3035", 144+i,181-i//2, 144+i,185-i//2)


def planter(room, x, y):
    c = room.cel(x, y)
    c.oval("ae674c", -14,-5, 20,5)
    c.polygon("9b4525", -12,-19, 12,-19, 9,-3, 6,0, -6,0, -10,-4, edge=INK)
    c.polygon("ee8242", -10,-17, 4,-16, 2,-2, -6,-2, -9,-5)
    c.line("ffdc8a", -8,-13, -7,-6, -5,-4, w=2)
    c.oval("da602f", -13,-22, 13,-12, edge=INK)
    c.oval("633534", -12,-24, 12,-15, edge=INK)
    c.line("ffb55b", -12,-17, -5,-14, 3,-14)
    c.line("23534e", 0,-17, 3,-47, 12,-57, w=2)
    c.line("246657", 0,-17, -7,-39, -14,-42, w=2)
    c.line("316354", 3,-20, 10,-37, 18,-37, w=2)
    for a,b,dx,dy in ((-6,-38,-6,-17),(3,-42,-2,-19),(6,-44,12,-14),(2,-34,16,-8),
                      (-7,-32,-11,-10),(0,-26,-17,-4),(1,-31,5,-11),(4,-23,15,-8),(-3,-23,-9,-6)):
        s = 1 if dx>0 else -1
        X,Y = a+dx,b+dy
        m,n = (X+a)//2,(Y+b)//2
        c.polygon("185638", a,b, m-5*s,n-3, X-s,Y, X+2*s,Y+1, m+5*s,n+5, edge=INK)
        c.polygon("49943d", a,b-1, m-4*s,n-3, X,Y+1, m,n+1)
        c.line("b7da51", a,b-2, m-s,n-2, X-s,Y+2)
        c.line("2b7142", a+s,b-1, m+4*s,n+3)


def case(room):
    c = room.cel(48,107)
    c.box(0,0,22,48,60,"f3bc77","a25a39","66383a")
    c.line("ffc871", -21,-69, -1,-59, 0,-59, 47,-82)
    c.line("eb9d56", -19,-67, -19,-48)
    for row in (-3,-30):
        c.polygon("482739", 2,row-24, 46,row-46, 46,row-22, 2,row, edge=INK)
        c.line("efac5a", 2,row-1, 45,row-23)
        c.line("884333", 2,row, 45,row-22)
    for i,(x,h,color) in enumerate([(4,18,BLUE),(8,16,"eee9c5"),(12,19,"c33c2b"),(16,15,RED),
                                     (20,17,"ffbd46"),(26,18,"588887"),(30,17,"e5a75b"),(34,16,"fcd6a5"),
                                     (38,20,"4086a0"),(42,17,"7ac89c")]):
        b = -31-x//2
        c.polygon(color, x,b, x,b-h, x+3,b-h-2, x+3,b-2)
        c.line(IVORY, x,b-h+2, x+2,b-h+1)
        c.line("482739", x+3,b-h-1, x+3,b-2)
        c.line("f9c974" if i%3 else IVORY, x,b-3, x+2,b-4)
    c.polygon("315062", 4,-23, 25,-33, 25,-17, 4,-7, edge=INK)
    c.line("c9ddd2", 10,-21, 18,-25, w=2)
    c.box(6,-60,16,20,3,"f44d26","dd4d2c","fbe0ac")
    c.box(4,-63,16,20,3,"3589a2","1b5675","eed4a5")
    c.box(5,-66,14,18,2,"ffcf62","a46036","fff1c1")
    # San Francisco postcard.
    c.polygon("83513b", 19,-72, 21,-94, 39,-103, 37,-81, edge=INK)
    c.polygon("ffebbb", 21,-75, 23,-93, 37,-100, 35,-82)
    c.polygon("72aec0", 23,-79, 24,-92, 35,-97, 34,-84)
    c.oval("ffde69", 25,-92, 29,-88)
    c.polygon("347991", 23,-82, 35,-88, 34,-84, 23,-78)
    c.line("ffe6a6", 24,-80, 31,-84)
    c.line("8b3831", 23,-83, 35,-89)
    c.line("b33e1c", 23,-85, 26,-90, 29,-88, 32,-94, 35,-91)
    c.line("ef411d", 26,-91, 26,-82)
    c.line("aa321c", 32,-95, 32,-85)
    c.line("ff8040", 31,-93, 31,-86)
    c.line("ffb14d", 23,-84, 34,-89)
    c.polygon(IVORY, -17,-62, -6,-56, -6,-41, -17,-47, edge="88503d")
    c.line(RED, -12,-57, -11,-56, w=2)
    c.line("b58056", -15,-54, -9,-51)
    c.line("b58056", -15,-52, -11,-50)
    c.line("b58056", -15,-50, -10,-47)


def soda_machine(room):
    """The open bench unit, seen across the end with the loose cables."""
    c = room.cel(31,126)
    c.oval("965432", -23,-17, 35,2)
    c.box(0,0,22,34,22,"d58343","ae5732","613137")
    c.polygon("66343a", -20,-29,-2,-20,-2,-3,-20,-12,edge=INK)
    c.line("e59047", -20,-19,-2,-10)
    c.line("cb7340", -15,-23,-9,-20, w=2)
    c.line("ffa94d", -14,-24,-10,-22)
    c.line("ad5e33", 2,-16,18,-24)
    c.box(0,-21,26,38,4,"96512f","bc6233","723936")
    c.line("ffe8a2", -25,-36,0,-24,37,-42)
    c.line("503239", -26,-32,0,-19,23,-30)

    c = room.cel(32,98)
    # Plinth, open end, back wall and the lip around the top.
    c.box(0,0,23,31,3,"3e4252","353746","252432")
    c.polygon("424456", -23,-14,-23,-45,8,-60,8,-29,edge=INK)
    c.polygon("252639", -20,-17,-20,-43,6,-56,6,-30)
    c.polygon("313645", 7,-59,30,-48,30,-17,7,-28,edge=INK)
    c.polygon("161927", 9,-55,27,-46,27,-21,9,-29)
    c.line("949ba6", -22,-45,8,-60,30,-49)
    c.line("656976", -21,-44,6,-57)
    c.line("7e858f", 7,-57,7,-33)
    c.line("6e6d79", -22,-43,-22,-15)
    c.line("141625", -20,-16,-2,-7,23,-20)
    # Controller, headers and wiring.
    c.polygon("091d2a", -18,-38,1,-47,1,-29,-18,-20,edge=INK)
    c.polygon("196052", -17,-37,0,-45,0,-30,-17,-22)
    c.line("65a575", -16,-37,0,-45)
    c.line("d8e0d0", -15,-37,-2,-43,w=2)
    c.rect("172633", -13,-34,-10,-30)
    c.line("b7c58f", -13,-35,-10,-36)
    c.oval("15262c", -8,-40,-2,-33,edge="769783")
    c.line("539889", -3,-38,-3,-36)
    c.line("dbbb63", -8,-32,-3,-34)
    c.line("111628", -6,-25,-6,-17,-9,-14,-14,-14)
    c.polygon("121723", 4,-32,11,-45,18,-42,13,-27)
    c.line("8f9089", 11,-45,18,-42)
    c.line("70c875", 10,-46,13,-45,w=2)
    c.line("8c756e", 0,-35,2,-36,4,-44,7,-47,10,-47,12,-45,w=2)
    c.line("fff1c2", 0,-36,2,-37,4,-45,7,-48,10,-48,12,-46)
    c.line("bcac8b", -13,-34,-21,-34,-26,-30,-27,-22,-27,-17,-24,-14,-20,-14,w=2)
    c.line("fff4d3", -14,-35,-21,-35,-26,-31,-28,-24,-28,-18,-25,-15,-21,-15)
    c.rect("fffbe7", -17,-36,-14,-33)
    c.line("a7b5b5", -18,-18,-16,-19,-11,-17,-9,-14,-9,-9,w=3)
    c.line("fff7d9", -18,-19,-16,-20,-11,-18,-9,-15,-9,-10)
    # The long cover is vertically fluted, with a notch at the top.
    c.polygon("161b29", -1,0,-1,-34,30,-49,30,-15,edge=INK)
    for i in range(1,30,2):
        c.line("444856" if i < 13 else "343949", i,-33-i//2,i,-3-i//2)
        c.line("676a74" if i < 13 else "555969", i,-33-i//2,i,-29-i//2)
    c.line("b0aaa0", 0,-34,14,-41)
    c.line("a19a95", 17,-42,30,-49)
    c.line("111724", 14,-41,14,-39,16,-40,16,-42)
    c.line("777b7b", 0,-32,0,-3)
    c.rect("121520", 3,-11,4,-10)
    c.line("7d7471", 9,-40,11,-44,14,-46,18,-46,21,-43,22,-36,21,-23,19,-15,15,-7,w=3)
    c.line("fff0ca", 9,-41,11,-45,14,-47,18,-47,21,-44,22,-37,21,-24,19,-16,15,-8,w=2)
    c.line("fffbea", 10,-43,14,-47,18,-47,21,-44)
    c.line("d4c4a3", 15,-8,13,-4,10,1,6,1,-4,-2,-6,-10,w=2)
    c.line("fff5d5", 15,-9,13,-5,10,0,6,0,-4,-3,-6,-11)
    c.polygon("e4d3ab", 3,-9,12,-13,14,-12,14,-5,4,0,2,-1,edge=INK)
    c.line("fffcef", 4,-8,12,-12,w=2)
    c.line("948e8b", 6,-5,11,-7)
    c.line("121928", -19,-13,-14,-7,-14,-1,-11,3,-4,6,0,5,4,2)


def board_lights(image):
    c = Cel(image,32,98)
    c.polygon("12614d", -17,-29,-4,-35,-4,-28,-16,-22)
    c.line("0fae73", -16,-27,-6,-31,w=4)
    c.line("34f690", -16,-26,-6,-30,w=2)
    c.oval("1ef9ab", -15,-31,-10,-25)
    c.oval("38ffdd", -10,-33,-6,-29)
    c.rect("effffa", -13,-29,-12,-27)
    c.rect("e7fff8", -8,-32,-7,-31)
    c.line("257059", -19,-15,-11,-11,-4,-14,w=4)
    c.line("31e385", -17,-16,-11,-13,-7,-15,w=2)
    c.line("70ffab", -15,-15,-12,-14)
    c.line("3db574", -15,-9,-10,-7,w=2)
    c.line("27b381", 3,-26,3,-23)
    c.line("129762", 5,-26,5,-24)


def desk(room):
    c = room.cel()
    c.polygon("b87751", 80,103, 147,71, 241,114, 155,159)
    c.polygon("905a49", 95,97, 144,72, 231,115, 163,148)
    c = room.cel(-2,5)
    c.box(108,113,6,36,38,"8b5351","654044","3e3641")
    c.box(174,146,28,44,37,"593841","995337","6a3936")
    for j in (0,11,22):
        c.polygon("bd6b3b", 147,99+j, 172,111+j, 172,120+j, 147,108+j, edge=INK)
        c.line("e7984f", 148,100+j, 171,111+j)
        c.line("542d32", 156,107+j, 163,110+j, w=2)
        c.line("ffd579", 156,106+j, 162,109+j)
    c.line("8b4730", 176,110, 176,144)
    c.box(174,110,82,56,5,"d4813e","b7622e","68331f")
    c.line("ffdf89", 94,64, 174,104, 228,77)
    c.line("ffaf5b", 94,66, 173,105)
    c.polygon("9f5429", 100,65, 146,42, 224,79, 176,102)
    for i in (0,8,16):
        c.line("b86332", 146+i,44+i//2, 169+i,55+i//2)
        c.line("8e4421", 198-i,68+i//2, 214-i,76+i//2)
    c.line("eb994f", 136,90, 175,110, 226,84)
    c.polygon("784340", 109,72, 149,92, 149,96, 109,76)
    laptop(room)
    phone(room)
    c = room.cel(8,-13)
    # Mug.
    c.oval("63393b", 177,90, 192,96)
    c.oval(RED, 186,84, 194,91, edge=INK)
    c.oval("c6763c", 188,86, 192,89, edge=INK)
    c.polygon("a02819", 178,82, 189,82, 188,92, 185,94, 181,94, 178,92, edge=INK)
    c.rect(RED, 179,84, 185,92)
    c.line("ff9454", 180,85, 180,91)
    c.oval("72342c", 178,80, 189,85, edge=INK)
    c.line("ffde91", 179,83, 181,84, 186,84, 188,83)
    if room.is_loop:
        return
    c = room.cel(190,66,("steam",2.7,"0%,100%{opacity:0}20%{opacity:.7}45%{transform:translate(1px,-2px)}70%{transform:translate(-1px,-4px);opacity:.4}85%{opacity:0}"))
    c.line("fff6ca", 0,0, -1,-3, 1,-6, 0,-8)
    c.line("fff6ca", 4,-1, 5,-3, 4,-5)


def phone(room):
    c = room.cel(171,97)
    c.polygon("8f5241", -13,-5, 6,-15, 19,-10, 2,2, -2,2)
    c.polygon("657286", -11,-6, 6,-14, 17,-9, 17,-7, 1,1, -2,1, -11,-4, edge=INK)
    c.line("c0d6d8", -10,-5, -2,-1)
    c.polygon("13172c", -11,-6, 5,-14, 7,-14, 17,-9, 0,0, -2,0, -11,-5, edge=INK)
    c.polygon("2a4a71", -9,-6, 5,-13, 7,-13, 15,-9, -1,-1)
    c.polygon("48769a", -9,-6, 3,-12, -2,-3, -5,-4)
    c.line("91bbce", -7,-6, -3,-8)
    c.line("12182a", 9,-11, 11,-10)
    c.line("e0f3ea", -6,-5, -3,-4)
    c.line("3fa6ba", 0,-7, 5,-10)
    c.line("72d4da", 0,-7, 3,-9)
    c.line("28618d", 2,-6, 8,-9)
    c.line("c8ebfa", 5,-12, 6,-12)


def laptop(room):
    c = room.cel()
    # The palm rest and its thin aluminum edge.
    c.polygon("864639", 103,78, 126,64, 174,79, 148,97, 143,97)
    c.polygon("6f7d93", 104,77, 126,63, 168,79, 168,81, 146,95, 143,95,
              104,80, edge=INK)
    c.line("a6b5c4", 146,94, 166,81)
    c.line(INK, 160,86, 162,85)
    c.polygon("c6d2db", 104,77, 126,63, 167,79, 145,93, 143,93, edge=INK)
    c.line("f8fcf4", 120,83, 143,92, 145,92, 165,79)
    c.line("718296", 121,84, 127,86)
    c.polygon("b0bfce", 118,81, 124,77, 139,83, 133,87, edge="73839a")
    c.line("ecf0e8", 121,83, 133,88, 139,84)
    c.polygon("232537", 114,72, 127,65, 164,79, 151,86, edge="77849b")
    for row in range(3):
        for col in range(10):
            if row == 0 and 3 <= col <= 6:
                continue
            dx = round(3.5*col) + row%2
            x, y = 117+dx+4*row, 72+round(dx*7/18)-2*row
            c.line("526076", x,y, x+1,y)
            c.line("94a5b7", x+2,y, x+3,y-1)
    c.line("74839a", 128,76, 140,81)
    c.polygon("647388", 113,72, 125,64, 131,67, 116,76)
    c.line("202134", 126,63, 167,79, w=2)
    # The lid leans away from the keyboard.
    c.polygon("8295a9", 125,62, 130,36, 132,34, 135,34, 174,49,
              175,51, 169,79, 167,80, edge=INK)
    c.line("f9ffff", 132,35, 134,35, 173,50)
    c.line("c1d2d9", 174,51, 168,78)
    c.polygon("212537", 125,62, 130,37, 132,35, 172,51, 173,52, 167,79, edge=INK)
    c.line("526477", 131,65, 163,77)
    c.line("a9bbcc", 152,44, 153,44)
    if room.is_loop:
        design(room)
        room.timed("alert", {
            0:0, ALERT:1, ALERT+40:2, ALERT+80:3, ALERT+120:4,
            ALERT+200:3, ALERT+240:5, ALERT+680:2, ALERT+720:1, ALERT+760:0,
        }, alert)
    else:
        room.poses("apps", 7, {0:0, 21:1, 26:2, 38:3, 65:4, 70:0}, laptop_app)


def alert(image, pose):
    """A single pop from the lip of the laptop, with a two-pixel overshoot."""
    if not pose:
        return
    c = Cel(image, 152, 38)
    if pose == 1:
        c.rect(RED, -2,-4, 2,0, edge=INK)
        return
    if pose == 2:
        c.polygon(RED, -5,-9, -4,-10, 4,-10, 5,-9, 5,-3, 1,-3, 0,-1,
                  -1,-3, -5,-3, edge=INK)
        c.rect("fffaf0", -1,-8, 0,-6)
        return
    c.y -= {3:1, 4:2, 5:0}[pose]
    c.polygon("a62419", -7,-16, -5,-18, 5,-18, 7,-16, 7,-6, 5,-4,
              2,-4, 0,0, -2,-4, -5,-4, -7,-6, edge=INK)
    c.polygon(RED, -6,-16, -5,-17, 5,-17, 6,-16, 6,-8, 5,-6, -5,-6, -6,-7)
    c.line("ff8862", -5,-15, -4,-16, 3,-16)
    c.rect("ffffff", -1,-15, 1,-11)
    c.line("ffffff", -1,-8, 1,-8, w=2)


def check(image, step):
    if not step:
        return
    c = Cel(image,152,38-step)
    if step in (1, 24):
        c.rect("34e589", -1,-2, 1,0, edge="086249")
        return
    if step in (3, 20):
        c.oval("19bf74", -4,-7, 4,1, edge=INK)
        c.line("ffffff", -2,-3, 0,-1, 3,-5)
        return
    c.polygon("086249", -7,-11, -3,-14, 3,-14, 7,-11, 7,-4, 3,0,
              -3,0, -7,-4, edge=INK)
    c.polygon("10b96a", -6,-10, -3,-13, 3,-13, 6,-10, 6,-6, 3,-3, -3,-3, -6,-6)
    c.line("78ffbe", -5,-10, -3,-12, 2,-12)
    for y in (-1,0,1):
        c.line("ffffff", -4,-8+y, -1,-5+y, 4,-10+y)


class Display(Cel):
    """Draw a window on the plane of the open lid."""

    def points(self, xy):
        return [(self.x+x-round(y/5), self.y+y+round(x*7/18))
                for x,y in zip(xy[::2],xy[1::2],strict=True)]


def production():
    # Two builds per lap. Freeze just before inspection passes, then finish it
    # on the AI's reply. The opening lands midway through cutting the slots.
    yield 0, (BUILD-ALERT)//80*80
    for start in (RESUME, RESUME+BUILD):
        for ms in range(0,BUILD,80):
            yield (start+ms) % (CYCLE*1000), ms


def design(room):
    frames = {time:(False,ms) for time,ms in production()}
    frames[ALERT] = (True,0)
    room.timed("apps", frames, cad)
    checks = {0:0}
    pop = {0:1, 40:3, 80:6, 120:8, 160:9, 240:8, 320:7, 520:8,
           640:9, 720:10, 800:12, 840:14, 880:20, 920:24, 960:0}
    for start in (RESUME, RESUME+BUILD):
        for done in (0, 3440, 5600):
            checks.update({(start+done+dt) % (CYCLE*1000): step for dt,step in pop.items()})
    room.timed("check", checks, check)


def cad(image, pose):
    """Project the bracket twice, through the CAD camera and onto the tilted lid."""
    stalled, ms = pose
    c = Display(image,133,38)
    c.polygon("d2f2fe", 0,0, 37,0, 37,23, 0,23)
    for i in range(5,37,5):
        c.line("afe1f3", i,2, i,22)
    for j in (6,11,16,21):
        c.line("afe1f3", 3,j, 36,j)
    c.polygon("17456c", 0,0, 37,0, 37,2, 0,2)
    c.polygon("3977ac", 0,2, 3,2, 3,23, 0,23)
    for y in (4,8,12,16,20):
        c.line("9bddfa", 1,y, 2,y)
    for x in (2,5,8):
        c.line("dfedfe", x,1, x+1,1)
    light = RED if stalled else "0baf62"
    c.line(light, 4,22, 36 if stalled else 4+round(32*ms/BUILD),22)
    c.polygon(light, 31,0, 37,0, 37,2, 31,2)
    c.line("ffe294" if stalled else "8fff9c", 32,1, 36,1)

    def ease(start, duration):
        t = min(1, max(0, (ms-start)/duration))
        return t*t*(3-2*t)

    angle = radians(57 - 40*ease(0,960) + 32*ease(1560,2240)
                    + 23*ease(4600,920) - 38*ease(5520,1120) + 23*ease(6640,960))
    u, v = cos(angle), sin(angle)

    def xyz(x,y,z):
        return 20 + round(x*u+y*v), round(16.6 + .35*(y*u-x*v) - .9*z)

    def block(a,b,d,e,bottom,top,selected):
        p,q,r,s = (xyz(x,y,top) for x,y in ((a,b),(d,b),(d,e),(a,e)))
        edge = "067454" if selected else INK
        front, side, lid = ("24c47e","119775","87ffab") if selected else (RED, PRINT_SIDE, PRINT_TOP)
        if top > bottom:
            c.polygon(side, *p,*s,*xyz(a,e,bottom),*xyz(a,b,bottom), edge=edge)
            c.polygon(front, *s,*r,*xyz(d,e,bottom),*xyz(a,e,bottom), edge=edge)
        c.polygon(lid, *p,*q,*r,*s, edge=edge)
        c.line("d4ffc3" if selected else PRINT_LIGHT, *p,*s)

    # The base goes from a constrained sketch to a solid, then two through slots.
    sketch = 1040 <= ms < 2080
    height = round(3*ease(1520,560)) if sketch else 3
    block(-11,-7,11,7,0,height,sketch)
    if sketch:
        for x in (-11,11):
            for y in (-7,7):
                cx,cy = xyz(x,y,height)
                c.polygon("04765d", cx-1,cy-1, cx+1,cy-1, cx+1,cy+1, cx-1,cy+1)
        return
    for y,cut in ((-3,2640),(3,3440)):
        if 2080 <= ms < cut-480:
            continue
        a,b = xyz(-7,y,3), xyz(1,y,3)
        c.line(PRINT_LIGHT, a[0],a[1]+2, b[0],b[1]+2)
        c.line("00f38f" if cut-480 <= ms < cut else PRINT_BASE, *a,*b, w=2)
    if ms < 1040 or ms >= 3760:
        for y,start in ((-7,3760),(2,4400)):
            rise = 7 if ms < 1040 else round(7*ease(start,960))
            if rise or ms >= start:
                block(6,y,11,y+5,3,3+rise,rise < 7)


def fork_model(image):
    c = Cel(image,137,56)
    c.polygon("7fb9cb", -1,3, 22,3, 22,10, 6,9, -1,6)
    c.polygon(PRINT_SIDE, 0,1, 16,-1, 24,5, 23,8, 6,8, -1,4, edge=INK)
    c.polygon(RED, 0,1, 15,-1, 23,4, 7,5, edge=INK)
    c.line(PRINT_LIGHT, 2,2, 14,0)
    for u, v in ((7,3),(13,2)):
        c.line(PRINT_LIGHT, u,v+1, u+2,v+1)
        c.line(PRINT_BASE, u,v, u+2,v)
    c.polygon(PRINT_TOP, 15,0, 16,-7, 19,-6, 18,-2, 21,-1, 22,-5, 25,-4,
              24,4, 22,5, 17,3, edge=INK)
    c.line(RED, 16,0, 18,2, 22,4)
    c.line("fff3a4", 17,-5, 17,-2)
    c.polygon(INK, 19,3, 25,8, 23,8, 24,11, 22,12, 21,9, 19,11)
    c.polygon("ffffff", 20,5, 23,7, 21,7, 23,10, 22,10, 21,8, 20,9)


def laptop_app(image, step):
    c = Display(image,133,38)
    c.polygon("d6f0fc", 0,0, 37,0, 37,23, 0,23)
    c.polygon("3977ac", 0,0, 37,0, 37,2, 0,2)
    for x,color in [(1,"ff6d54"),(3,"ffdc72"),(5,"b9ffd6")]:
        c.line(color, x,1, x,1)
    c.line("d5fbfa", 16,1, 22,1)

    if step in (0,1):
        c.polygon("8ec3e8", 0,3, 4,3, 4,23, 0,23)
        for y in (5,9,13,17,21):
            c.line("316780", 1,y, 3,y)
        fork_model(image)
        c.line("268497", 33,20, 35,20, 35,18)
    else:
        c.polygon("f1faf5", 0,3, 37,3, 37,23, 0,23)
        c.polygon("38556b", 0,3, 4,3, 4,23, 0,23)
        for y in (5,8,11,14):
            c.line("95cdd7", 1,y, 3,y)
        c.polygon("ffdf58", 15,5, 34,5, 34,11, 33,11, 33,13, 30,11, 15,11)
        c.line("82501f", 17,7, 31,7)
        c.line("82501f", 17,9, 25,9)
        if step >= 3:
            c.polygon("1d63b8", 8,13, 27,13, 27,19, 12,19, 9,21, 9,19, 8,19)
            c.line("e3f4ff", 10,15, 24,15)
            c.line("e3f4ff", 10,17, 20,17)
        else:
            for x in (10,13,16):
                c.line("1d63b8", x,16, x+1,16)

    if step in (1,4):
        c.polygon(INK, 6,9, 8,7, 30,7, 32,9, 32,16, 30,18, 8,18, 6,16)
        x = 16 if step == 1 else 8
        c.polygon("dae9f3", x,9, x+6,9, x+6,16, x,16)
        c.polygon(ORANGE, 9,11, 11,10, 13,11, 13,14, 9,14)
        c.polygon("df5126", 11,12, 13,11, 13,14, 11,14)
        c.line("ffedaa", 9,11, 11,12, 13,11)
        c.polygon("25a5d2", 17,10, 21,10, 21,14, 19,14, 18,15, 18,14, 17,14)
        c.polygon("55a5f8", 25,10, 29,10, 29,14, 25,14)
        c.line("def1f5", 26,12, 28,12)


def swivel(room):
    c = room.cel(84,118)
    c.oval("be7a53", -36,-8, 47,19)
    c.oval("915c4c", -22,-5, 36,14)
    for a,b in [(-12,-7),(18,-3),(25,8),(-2,16),(-23,5)]:
        c.oval(INK, a-3,b, a+3,b+6)
        c.oval("585469", a-2,b+1, a+1,b+4)
        c.line(INK, 0,0, a,b+1, w=5)
        c.line("57576f", 0,-2, a,b-1, w=2)
        c.line("a39e9b", a-1,b-1, a+1,b-1)
    c.rect(INK, -4,-20, 4,3)
    c.rect("9195a1", -3,-19, 2,1)
    c.rect("524b60", 0,-19, 3,2)
    c.box(5,-5,24,25,7,"b43b2c","8b312e","5a2932")
    c.box(5,-9,24,25,6,"f77736","df3825","912730")
    c.line("ff9b47", -17,-26, 5,-16)
    if not room.is_loop:
        backrest(c)


def backrest(c):
    c.polygon("9c322d", -28,-51, -25,-59, -8,-66, 7,-60, 1,-16, -19,-20, edge=INK)


def shoes(room):
    c = room.cel(96,104)
    c.polygon("27364f", -4,-15, 25,-14, 36,-9, 37,9, 24,14, 18,1, 2,3, edge=INK)
    c.polygon("334e6b", 25,-10, 33,-9, 35,-6, 35,8, 29,9, 28,-4)
    c.polygon("f0572c", 25,6, 34,6, 41,13, 40,17, 32,18, 25,14, edge=INK)
    c.line(IVORY, 26,13, 33,16, 39,15, w=2)
    c.polygon("2f4862", -12,-7, 9,-12, 28,-3, 30,15, 14,19, 11,6, -5,5, -12,1, edge=INK)
    c.polygon("547790", -2,-8, 8,-11, 25,-3, 28,0, 17,-1, 4,-3)
    c.polygon("22334a", -10,-7, 4,-1, 16,0, 18,11, 23,14, 14,15, 11,6, -4,4)
    c.line("6b8c99", 12,-6, 24,-2, 27,1)
    c.line("6386a3", 20,3, 26,2)
    c.line("3c5870", 20,10, 24,6)
    c.polygon("ba392a", 14,12, 27,12, 35,19, 35,23, 31,26, 21,26, 13,21, edge=INK)
    c.polygon(RED, 15,13, 26,13, 31,17, 25,21, 16,19)
    c.polygon("efe1c2", 14,20, 22,23, 30,23, 34,21, 33,24, 31,25, 21,25, 14,21)
    c.polygon(IVORY, 25,20, 28,17, 31,17, 34,20, 31,22, 26,22)
    c.line("f8dec3", 25,14, 23,17)
    c.line("f8dec3", 27,15, 25,18)
    c.line(ORANGE, 16,14, 19,15)


# One character per room pixel. Dots let the layer below show through.
DYES = {key: (*bytes.fromhex(color), 255) for key, color in {
    'k':INK, 'p':"3e2c25", 'b':"69412e", 'h':"976544", 't':"e4b57d",
    's':"bc5e49", 'm':"ec875d", 'f':"ffbe80", 'l':"ffdf9a", 'w':"fff1c2",
    'v':"152f47", 'n':"155188", 'd':"2776b6", 'a':"7cbae1", 'r':RED,
    'u':"c77355", 'j':"e89563", 'c':"f79162",
}.items()}


def stamp(image, x, y, pixels):
    data = image.load()
    for j, row in enumerate(pixels.strip("\n").splitlines()):
        for i, key in enumerate(row):
            if key != ".":
                data[x+i, y+j] = DYES[key]


def ink(image, layer):
    """Outline the joined shapes once, so no seam crosses the elbow or wrist."""
    alpha = layer.getchannel("A")
    for dx, dy in ((-1,0), (1,0), (0,-1), (0,1)):
        image.paste("#"+INK, (dx, dy, SIZE[0]+dx, SIZE[1]+dy), alpha)
    image.alpha_composite(layer)


def patch(image, x, y, pixels):
    layer = Image.new("RGBA", SIZE)
    stamp(layer, x, y, pixels)
    ink(image, layer)


HEAD = """
.................hhhhmmmmmmmmmm
.............hhhhhtttmffffffffffff
...........hhhtttttmmfffffllllllllfff
.........hhhttttttmmffffllllllllllllfff
.......hhhhtttttmmmfffflllllwwwwwwllllff
......hhhttttthhmmffffllllwwwwwwwwwwllfff
.....hhhtttthhhmmfffflllwwwwwwwwwwwwlllfff
....hhhtttthhhmmfffflllwwwwwwwwwwwwwllllfff
...bhhtttthhhmmfffflllwwwwwlllllllllllllfff
...bhhttthhhhhmmfffllllwwllllllllllllllllfff
..bhhttthhhhhhmmfffllllllllllllllllllllllfff
..bhhttthhhhhhmmfffllllllllllllllllllllllffff
.bbhhhthhhhhhhmmfffflllllllllllllllllllllffff
.bbhhhhhhhhhhhbmmffffllllllllllllllllllllffff
.bhhhhhbhhhhhhbbmmfffflllllllllllllllllllffff
bbhhhhhbbhhhhhhbbbmmffffllllllllllllllllfffff
bbhhhbbbhhhhhhhbbbmmfffffflllllllllllllffffff
bbhhhbbbbhhhhhbbbmmffffffffffllllllffffffffff
bbhhbbbbbbbbhhbbbmmffffffffffffffffffffffffff
bbhbbbbbbbbbhbbbmmfffffffffffffffffffffffffff
bbbbbbbbbbbbbbbbmffffffffffffffffffffffffffff
bbbbbbbbbbbbbbbmfffffffffffffffffffffffffffff
bbbbbbbbbbbbbbbmfffffffffffffffffffffffffffff
bbbbbbbmmmmmbbbmfffffffffffffffffffffffffffff
.bbbbbmfffffmmbmfffffffffffffffffffffffffffff
.bbbbmfffllffmbmfffffffffffffffffffffffffffff
.bbbbmfflllffmbmfffffffffffffffffffffffffffff
..bbbmffmmfffbmmfffffffffffffffffffffffffffff
..pbbmffssmffbmmmffffffffffffffffffffffffffff
...pbmmfssmffbmmmmfffffffffffffffffffffffffff
....pbmfffffmbuuuummmmfffffffffffffffffffffff
.....pmmfffmmuuuuuuuummmffffffffffffffffffmm
......psmmmmuuuuuuuuuuummmfffffffffffffffumm
.......psssuuuuuuuuuuuujjjjjjjjjjjjjjjjjjuu
.........pppuuuuuuuuuuujjjjjjjjjjjjjjjjjjuu
...........ppssuuuuuuuuuuuujjjjjjjjjjjjjuu
.............psssuuuuuuuuuuujjjjjjjjjjjjuu
...............ssssuuuuuuuuuuujjjjjjjjjuu
.................ssssuuuuuuuuuuuuuuuuuuu
...................ssssuuuuuuuuuuuuuuuu
......................sssssssssssssss
.........................sssssssss
"""

CHEEKS = """
..............lll
.............fllll
ccccc.......mfffffm.ccc
ccccc.......mmfffmm.ccc
.............mmmmm
"""
BROWS = """
...bbbb........bbb
.bbbbbbbb.....bbbbb
bb.....bb.....b
"""
LOOK = """
.kk..........kk
wkkk........wkkk
wkkk........wkkk
kkkk........kkkk
.pp..........pp
"""
DOWN = """
.kk..........kk
wkkk........wkkk
wkkk........wkkk
.pp..........pp
"""
BLINK = "pp.pp.......pp.pp\n.ppp.........ppp"
SQUINT = "ppkkk.......ppkkk\n.wkk.........wkk\n.ppp.........ppp"
MOUTH_CLOSED = "bb\n.bbbbbb"


def portrait(image, x, y, talking):
    head = Image.new("RGBA", SIZE)
    stamp(head, x-22, y-21, HEAD)
    stamp(head, x, y+5, CHEEKS)
    if not talking:
        stamp(head, x+10, y+12, MOUTH_CLOSED)
    ink(image, head)


def gaze(image, x, y, index):
    brow_y, eye_y, eyes = (
        (-3, 2, LOOK), (-2, 4, DOWN), (-2, 4, BLINK), (-4, 1, LOOK), (0, 4, SQUINT)
    )[index]
    brows = ".bbbbbb........bbb\nbb....bb......b...b" if index == 4 else BROWS
    stamp(image, x+2, y+brow_y, brows)
    stamp(image, x+5, y+eye_y, eyes)


def syllable(image, x, y, index):
    dx, dy, mouth = (
        (10, 12, MOUTH_CLOSED),
        (11, 12, "pppppp\n.pppp"),
        (11, 11, ".pppp\npppppp\n.pmmm"),
        (12, 11, ".pp\npppp\npppp\n.pp"),
        (11, 13, "bbbbb"),
    )[index]
    stamp(image, x+dx, y+dy, mouth)


def face(room, x, y, talking=False):
    portrait(room.cel().image, x, y, talking)
    eyes = {0:0, 13:2, 15:3, 30:0, 39:3, 52:0, 71:2, 73:1, 81:0} if talking else {
        0:0, 13:1, 21:2, 23:0, 40:3, 51:0, 60:1, 68:0, 85:2, 87:0,
    }
    room.poses("eyes", 7, eyes, lambda image,i: gaze(image,x,y,i))
    if talking:
        room.poses("talk", 7, {
            0:0, 2:1, 4:3, 6:2, 8:0, 10:1, 12:0,
            16:1, 19:0, 21:2, 23:1, 26:0, 28:2, 31:1, 34:0,
        }, lambda image,i: syllable(image,x,y,i))


TORSO = """
..............nnnnnnnnnnnnnnnnn
...........dddnnnnnnsssssnnnnnnn
.........dddddnnnnnsssssssnnnnnn
........ddaaadddnnnmmmmmmmsndddn
......dddaaaadddddnnnmmmmssndadd
.....dddddddddddddannnmmmsnddaad
....ddddddddddddddaaannssnnnnddd
...ddddddddddddddnndaaannnndddddd
..dddddddddddddddnvnddddndddddddd
..dddddddddnnnnnnnvnnnnvndddddddd
.ddddddddnnnnnnnnnvvnnnvnddddddddn
.ddddddnnnnnnnnnnnvvnnnvnddddddddd
.dddddnnnnnnnnnnnnnvnnnwwddddddddn
.ddddnnnnnnnnnnnnnnvnnnwwdddddddnnn
.nnnnnnnnnnnnnnnnnnvvnnvndddddddnnn
.nnnnnnnnnnnnnnnnnnvvnnvndddddddnnnn
nnnnnnnnnnnnnnnnnnvvvnnvndddddddnnnnn
nnnnnnnnnnnnnnnnnnvvvvnnnddddddnnnnnn
nnnnnnnnnnnnnnnnnnvvvvnnnddddddnnnnnnn
nnnnnnnnnnnnnnnnnnvvvvnnnddddddnnnnnnn
vnnnnnvvvvvvvvvvvvvvvnnnnndddnnnnnnnnn
vvvvvvvvvvvvvvvvvvvvvnnnnnnnnnnnnnnnnn
.vvvvvvvvvvvvvvvvvvvvnnnnnnnnnnnnnnnnvv
.vvvvvvvvvvvvvvvvvvvvnnnnnnnnnnnnnnnnvv
.vvvvvvvvvvvvvvvvvvvvnnnnnnnnnnnnnnnvvv
.vvvvvvvvvvvvvvvvvvvvvnnnnnnnnnnnnnvvvv
.vvvvvvvvvvvvvvvvvvvvvnnnnnnnnnnnnnvvvv
..vvvvvvvvvvvvvvvvvvvvvnnnnnnnnnnnvvvvv
..vvvvvvvvvvvvvvvvvvvvvvnnnnnnnnnvvvvv
..vvvvvvvvvvvvvvvvvvvvvvnnnnnnnnvvvvvv
..vvvvvvvvvvvvvvvvvvvvvvnnnnnnnnvvvvvv
...vvvvvvvvvvvvvvvvvvvvvnnnnnnnnvvvvvv
....vvvvvvvvvvvvvvvvvvvvvnnnnnnvvvvvv
.....vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
.......vvvvvvvvvvvvvvvvvvvvvvvvvvv
.........vvvvvvvvvvvvvvvvvvvvvvv
.............vvvvvvvvvvvvvvvv
"""


def torso(room, x, y):
    patch(room.cel().image, x-20, y+5, TORSO)


# Lift the fingertips while the wrist stays planted. Both hands use both poses.
PALM = ("""
.......llllll
.....llllllllff
....llllffffffff
..lllffffffffffff
.llffffffffffffff
lfffffffffffmmfff
fffffffffffmmmffm
fffffffffmmm.mmmm
ffffffffmm....ss
fffffffmm
.mmmmmms
""","""
........llllll
......lllllllff
.....lllffffffff
...lllfffffffffff
..llffffffffmmfff
.llffffffffmmmffm
lffffffffmmm.mmmm
ffffffffmm....ss
fffffffmm
ffffffmm
mmmmms
""")
FOREARM = """
....................llff
..................llffff
................llffffff
..............llffffffff
............llffffffffff
..........llffffffffffff
........llffffffffffffmm
......llffffffffffffmmm
....llffffffffffffmmm
..llffffffffffffmmm
.llfffffffffffmmm
ffffffffffffmmm
ffffffffffmmm
ffffffffmmm
ffffffmmm
ffffmmm
mmmmm
"""
NEAR_ELBOW = """
.......mmmmmm
.....mmmmmmffff
....mmmmmmmmmmmm
....mmmmmmmmmmfff
.....mmmmmmfffffff
.....mmmmffffffffll
......mmfffffffffllll
.......mmffffffffffff
........mmmffffffffff
.........mmfffffffff
..........mmmffffff
...........mmmmfff
.............mmmmmmmm
...............sssssss
"""
WATCH = """
..kkk
.kkadk
kkaaddk
kaddddk
kaddddk
.kdddk
..kkkk
...kk
"""
FAR_ELBOW = """
......mmmmmmm
....mmmmmmffff
...mmmmmmmfffff
..mmmmmmffffffff
..mmmmffffffffff
.mmfffffffffffff
.mmfffffffffffff
.mmffffffffffffm
.mmmfffffffffmmm
..mmmffffffmmm
...mmmmffmmm
.....mmmmm
"""
FAR_SLEEVE = """
.....dddddd
...ddddaaaddd
..dddaaaaddddd
.ddddddddddddnn
.ddddddddddnnnnn
nddddddddnnnnnnn
nddddddnnnnnnnnnv
nddddnnnnnnnnnnvv
nndnnnnnnnnnvvvvv
nnnnnnnnnnvvvvv
nnnnnnnnvvvvv
nnnnnnvvvvv
nnnnvvvvv
nnvvvvv
"""
NEAR_SLEEVE = """
.........dddddddd
......ddddaaaaddddd
.....ddaaaaaaddddnnn
....daaaaddddddddnnnn
...daadddddddddnnnnnnn
..dddddddddddnnnnnnnnn
.dddddddddnnnnnnnnnnnn
.dddddddnnnnnnnnnnnnnv
.ddddddnnnnnnnnnnnnnnv
.dddnrrrrrnnnnnnnnnnvv
.ddnnrwwrrnnnnnnnnvvvv
.nnnnrrrrrnnnnnnvvvvvv
.nnnnnnnnnnnnnvvvvvv
.nnnnnnnnnvvvvvvvv
.nnnnnvvvvvvvvv
.vvvvvvvvvvv
.vvvvvvvv
"""


def typing_arm(x, y, lift):
    arm = Image.new("RGBA", SIZE)
    stamp(arm, x, y+5, FOREARM)
    stamp(arm, x+21, y-lift, PALM[lift])
    return arm


def far_keys(image, lift):
    arm = typing_arm(96, 65, lift)
    stamp(arm, 98, 73, FAR_ELBOW)
    ink(image, arm)
    patch(image, 98, 62, FAR_SLEEVE)


def near_keys(image, lift):
    arm = typing_arm(101, 76, lift)
    stamp(arm, 84, 84, NEAR_ELBOW)
    stamp(arm, 116, 83, WATCH)
    ink(image, arm)
    patch(image, 76, 71, NEAR_SLEEVE)


class Rocker(Cel):
    """The back hinges at the round pin above the wheels."""

    def __init__(self, image, tilt):
        super().__init__(image,84,118)
        angle = radians(tilt * 1.6)
        self.cos, self.sin = cos(angle), sin(angle)

    def points(self, xy):
        return [(68 + round((x+16)*self.cos + (y+17)*self.sin),
                 101 + round((y+17)*self.cos - (x+16)*self.sin))
                for x,y in zip(xy[::2],xy[1::2],strict=True)]


def cushion(c):
    c.polygon("822414",-30,-56,-26,-62,-19,-62,-9,-56,-5,-51,-6,-37,
        -11,-26,-10,-16,-16,-10,-22,-12,-28,-19,-31,-42,edge=INK)
    c.polygon("de3020",-29,-55,-25,-60,-19,-60,-11,-55,-7,-49,-8,-37,-13,-25,-12,-15,-16,-13,
        -20,-14,-26,-19,-29,-39)
    c.polygon(ORANGE, -27,-56, -24,-60, -19,-60, -11,-55, -7,-50, -8,-41, -11,-44, -13,-51, -19,-54)
    c.line("ffd179", -26,-58, -23,-59, -19,-59, -13,-56)
    c.polygon("aa2825", -29,-50, -24,-48, -20,-39, -20,-23, -14,-17, -17,-14, -24,-18, -27,-26)
    c.polygon("392637", -30,-50, -27,-49, -23,-40, -22,-27, -18,-20, -19,-16, -25,-20, -29,-29)
    c.line("575367", -28,-46, -25,-39, -24,-28)
    c.line("fa7141", -16,-37, -12,-35)
    c.line("fa7141", -17,-34, -13,-32)
    c = Cel(c.image,84,118)
    c.line(INK, -13,-16, -1,-23, 7,-18, w=4)
    c.line("4c4e66", -12,-17, -1,-24, 7,-19, w=2)
    c.oval(STEEL, -19,-20, -12,-13, edge=INK)
    c.oval("a38477", -17,-18, -15,-16)


LOOSE_HAND = """
....llllll
..llllllllfff
.llffffffffffff
lfffffffffffffff
fffffffffffffffff
fffffffffffffffff
fffffffmmmmffmfff
ffmmmmm...mmm.mmm
mm
"""
LAP_HAND = """
..llllll
.llllllllff
llfffffffffff
ffffffffffffff
fffffffffffffff
ffffffffffffffff
ffffmmfffffffffff
mmmm..mmmffmfffff
.........mmmffmff
............mm.mm
"""


def resting_arm(image, back, reach, near):
    if not reach:
        (near_keys if near else far_keys)(image, 0)
        return

    # The wrists lift clear of the keys, then drop almost vertically onto the lap.
    t = reach / 24
    dx = -17 * t * (2-t)
    dy = round(18*t*t - 12*t*(1-t))
    shoulder = round(back*2/3)
    if near:
        ex, ey = 101-round(shoulder+9*t), 93+round(6*t)
        wx, wy = 119+round(dx), 86+dy
    else:
        ex, ey = 102-round(shoulder+4*t), 81+round(6*t)
        wx, wy = 114+round(dx*.65), 75+dy
    arm = Image.new("RGBA", SIZE)
    c = Cel(arm,0,0)
    c.polygon("ec875d", ex-2,ey-3, wx+4,wy-5, wx+4,wy+2, ex,ey+4, ex-3,ey+3)
    c.polygon("ffbe80", ex-2,ey-4, wx+4,wy-5, wx+4,wy+1, ex,ey+2, ex-3,ey+1)
    c.line("ffdf9a", ex,ey-4, wx+4,wy-5)
    palm = PALM[0] if t < .34 else LOOSE_HAND if t < .72 else LAP_HAND
    stamp(arm, wx+3, wy-10+round(5*t), palm)
    if near:
        stamp(arm, ex-17, ey-9, NEAR_ELBOW)
        stamp(arm, wx-3, wy-3-round(2*t), WATCH)
        ink(image, arm)
        patch(image, 76-shoulder, 71+back//4, NEAR_SLEEVE)
    else:
        stamp(arm, ex-4, ey-8, FAR_ELBOW)
        ink(image, arm)
        patch(image, 98-shoulder, 62+back//4, FAR_SLEEVE)


CURLED_HAND = """
.......llllll
.....llllfffff
....llffffffff
...llffffffmm
..llfffffffffm
.llffffffffffm
llffffffffffmm
lfffffffmmmms
fffffffmmmm
ffffffmmm
ffffmmm
mmmmm
"""
CHIN_HAND = """
.....lllllll
...llllffffff
..llffffffffm
.llffffffmmm
llffffffm
lffffffffffm
lffffffffffm
lffffffffmm
fffffffffm
fffffffmm
ffffffmm
ffffffmm
"""


def chin(image, lift):
    """Curl the fingers as the forearm swings up from the keyboard."""
    t = lift / 12
    angle = radians(21 + 57*t)
    u, v = cos(angle), sin(angle)
    ex, ey = 101-round(3*t), 93+round(2*t)

    def point(along, across):
        return ex+round(along*u+across*v), ey+round(-along*v+across*u)

    arm = Image.new("RGBA", SIZE)
    c = Cel(arm,0,0)
    stamp(arm, ex-17, ey-9, NEAR_ELBOW)
    c.polygon("ec875d", *point(-2,-4), *point(22,-4), *point(22,3),
              *point(0,5), *point(-3,3))
    c.polygon("ffbe80", *point(-1,-5), *point(22,-4), *point(22,2),
              *point(0,3), *point(-3,1))
    c.line("ffdf9a", *point(1,-5), *point(22,-4))
    wx, wy = point(19,0)
    if lift < 3:
        stamp(arm, wx+2, wy-10, PALM[1])
    elif lift < 8:
        stamp(arm, wx-1, wy-12, CURLED_HAND)
    else:
        stamp(arm, wx-5, wy-9, CHIN_HAND)
    c.line(INK, *point(17,-4), *point(17,3), w=3)
    ax, ay = point(17,0)
    stamp(arm, ax-3, ay-3, WATCH)
    ink(image, arm)
    patch(image, 76, 71, NEAR_SLEEVE)


def seated(image, pose):
    (back, head, far, near), eyes, mouth = pose
    chair = Rocker(image, back-12 if far == near == 24 else 0)
    backrest(chair)
    resting_arm(image, back, far, False)

    # Anchor the shirt at the seat, carrying the shoulders back under the head.
    shirt = Image.new("RGBA", SIZE)
    for row, pixels in enumerate(TORSO.strip().splitlines()):
        shift = round(back*(36-row)/54)
        stamp(shirt, 74-shift, 68+row, pixels)
    ink(image, shirt)
    cushion(chair)
    x, y = 93-head, 50+round(2*(head/12)**2)+(eyes == 4)
    portrait(image,x,y,True)
    gaze(image,x,y,eyes)
    syllable(image,x,y,mouth)
    if near < 0:
        chin(image, -near)
    else:
        resting_arm(image, back, near, True)


def lean(forward):
    """Sample separate motion curves at 25 fps, snapping only the finished poses."""
    def position(ms, delay, duration, travel):
        t = min(1, max(0, (ms-delay)/duration))
        if forward:
            # Peak speed one third of the way in, then brake gently at the desk.
            distance = (1-t)**3 * (1+3*t)
        else:
            # A slower weight shift into the cushion, at rest at both ends.
            distance = t*t*t*(10 - 15*t + 6*t*t)
        return round(travel*distance)

    # Head first on the way in. Hands first on the way out.
    cues = {}
    previous = None
    for ms in range(0, 1201, 40):
        if forward:
            body = position(ms, 80, 640, 12)
            head = position(ms, 0, 640, 12)
            far = position(ms, 120, 640, 24)
            near = position(ms, 160, 640, 24)
        else:
            far = position(ms, 0, 960, 24)
            near = position(ms, 80, 960, 24)
            body = position(ms, 120, 1000, 12)
            head = position(ms, 160, 1040, 12)
        pose = (body, head, far, near)
        if pose != previous:
            cues[ms] = (pose, 0, 0)
            previous = pose
    return cues


def at_desk(room):
    swivel(room)
    shoes(room)
    if not room.is_loop:
        room.poses("keys", 1.6, {0:0, 12:1, 28:0, 48:1, 56:0, 78:1, 88:0}, far_keys)
        torso(room,94,63)
        face(room,93,50)
        cushion(room.cel(84,118))
        room.poses("type", 1.6, {0:0, 8:1, 17:0, 35:1, 47:0, 62:1, 75:0, 88:1, 94:0}, near_keys)
        return

    ready, relaxed = (0,0,0,0), (12,12,24,24)
    cues = {
        ALERT+160:(relaxed,3,0), ALERT+280:(relaxed,3,1),
        ALERT+360:(relaxed,3,3), ALERT+520:(relaxed,3,1), ALERT+600:(relaxed,3,0),
    }
    # Two slow rocks through the loop seam. The wrists stay on the lap.
    previous = None
    for ms in range(ALERT-11200, ALERT+1, 40):
        back = 12 + round(2 * sin((ms-ALERT) * radians(360) / 5600))
        blink = -6120 <= ms < -5920 or -1000 <= ms < -840 or 1120 <= ms < 1280
        pose = (back,back,24,24), 2 if blink else 0, 0
        if not ms or pose != previous:
            cues[ms % (CYCLE*1000)] = pose
            previous = pose
    cues.update({ALERT+760+ms: pose for ms,pose in lean(True).items()})
    # Wrist arc, eyelids and pursed lips. Hold the chin before letting go.
    for ms,lift,eyes in (
        (-1600,0,1), (-1560,1,1), (-1520,2,1), (-1480,4,1),
        (-1440,6,1), (-1400,8,1), (-1360,10,4), (-1320,11,4), (-1240,12,4),
        (-480,12,0), (-400,11,0), (-360,10,0), (-320,9,0), (-280,7,0),
        (-240,5,0), (-200,3,0), (-160,2,0), (-120,1,0), (-40,0,0),
    ):
        cues[TRY+ms] = ((0,0,0,-lift),eyes,4 if eyes else 0)
    speech = {
        0:(0,0), 240:(0,1), 320:(0,2), 480:(0,0), 640:(0,3), 800:(0,1),
        960:(0,2), 1120:(0,0), 1200:(2,0), 1280:(2,1), 1320:(0,1), 1440:(0,0),
        1600:(0,3), 1840:(0,1), 1920:(0,0), 2080:(0,2), 2240:(0,1),
        2320:(0,0), 2480:(0,3), 2720:(0,1), 2800:(0,0),
        ON:(3,0), ANSWER:(0,0), 6800:(2,0), 6920:(0,0),
    }
    cues.update({TRY+ms: (ready,eyes,mouth) for ms,(eyes,mouth) in speech.items()})
    cues.update({TRY+8320+ms: pose for ms,pose in lean(False).items()})
    room.timed("derek", cues, seated)


def printer(room):
    c = room.cel(239,125)
    c.polygon("9a5428", -47,-12, -32,-28, 26,-13, 3,2, -9,4)
    c.box(0,0,40,28,24,"dfa261","a85734","683835")
    c.box(1,-22,42,30,4,"f7bf7b","da7042","9a4e34")
    c.line("ffdd8e", -39,-45, 1,-25, 29,-39)
    c.polygon("643638", 2,-19, 25,-31, 25,-15, 2,-3, edge=INK)
    c.polygon("c7793e", 4,-17, 9,-20, 9,-9, 4,-6)
    c.polygon("fbd781", 10,-20, 14,-22, 14,-11, 10,-9)
    c.polygon("318a91", 15,-23, 19,-25, 19,-15, 15,-13)
    c.polygon("905442", 21,-26, 23,-27, 23,-16, 21,-15)
    c.line(IVORY, 4,-13, 9,-15)
    c.line(MINT, 15,-19, 18,-21)
    c.box(0,-27,38,26,50,"6c818b","313840","1c222c")
    c.line("b5c3c3", -37,-95, -13,-107, 24,-89)
    c.line("9da9ad", -37,-94, 0,-76)
    c.polygon("3b4e63", 3,-74, 23,-84, 23,-41, 3,-31, edge=INK)
    c.polygon("1f2c41", 4,-72, 21,-81, 21,-43, 4,-34)
    c.polygon("2c3d53", 5,-71, 19,-79, 5,-50)
    c.polygon("5b7183", 5,-69, 7,-70, 7,-36, 5,-35)
    for j in range(4):
        c.line("59839a", 13,-53+j*2, 19,-56+j*2)
    c.polygon("778591", -34,-91, -3,-76, -3,-30, -34,-46, edge=INK)
    c.polygon("173e69", -33,-88, -5,-74, -5,-36, -33,-50, edge=INK)
    c.polygon("1f63a2", -31,-86, -6,-73, -6,-48, -17,-53, -31,-53)
    c.polygon("224559", -31,-79, -26,-77, -26,-55, -31,-54)
    c.polygon("6daddd", -30,-86, -27,-85, -27,-55, -30,-54)
    c.polygon(MINT, -12,-76, -8,-74, -8,-49, -12,-50)
    c.polygon("62a3dd", -33,-58, -12,-54, -5,-48, -5,-39, -33,-51)
    c.polygon("e5893c", -33,-56, -22,-61, -5,-53, -5,-44, -12,-41, -33,-52, edge=INK)
    c.polygon("ffd061", -32,-56, -22,-60, -6,-52, -6,-47, -12,-44)
    c.line("ffe875", -32,-54, -12,-44, -6,-47)
    c.line(INK, -20,-50, -12,-53, w=2)
    c.rect(INK, -22,-55, -20,-50)
    c.line("7a8791", -20,-52, -12,-54)
    c.line("defee8", -32,-84, -6,-71, w=2)
    c.line("7dd4f7", -32,-81, -6,-68)
    c.line("18243c", -33,-78, -6,-65, w=2)
    c.line("4e8b9e", -31,-75, -6,-63)
    c.polygon("3674a7", -32,-64, -23,-74, -19,-72, -32,-58)
    c.line("4d98de", -32,-60, -22,-72)
    c.line("84c5c4", -13,-47, -7,-54)
    c.line("9cbdc0", -33,-89, -6,-76)
    c.line("a3bfb9", -30,-46, -16,-39)
    c.line("ecba6b", -25,-42, -17,-38)
    c.line("63ebba", -9,-35, -6,-34, w=2)
    c.line("131e30", -2,-74, -2,-31)
    c.line("769aac", -1,-70, -1,-33)
    c.rect("2c3246", -4,-64, -2,-57, edge=INK)
    c.rect("a5c0c1", -4,-64, -4,-60)
    # The red bracket sits on the gold build plate beneath the moving nozzle.
    c.polygon(PRINT_SIDE, -28,-55, -21,-58, -12,-54, -12,-50, -19,-47, -28,-51, edge=INK)
    c.polygon(PRINT_TOP, -27,-55, -21,-57, -13,-54, -19,-51)
    c.line(PRINT_LIGHT, -27,-55, -19,-51, -13,-54)
    c.line(PRINT_BASE, -23,-55, -22,-55)
    c.line(PRINT_BASE, -19,-53, -18,-53)
    c.line(RED, -26,-53, -19,-50)
    c.rect(INK, -16,-52, -15,-49)
    c.polygon("5c6678", -40,-99, -27,-93, -27,-84, -40,-90, edge=INK)
    c.polygon("13283f", -39,-98, -28,-93, -28,-86, -39,-91)
    c.line("7cfde5", -38,-96, -32,-93)
    c.line(ORANGE, -38,-94, -34,-92)
    # Filament winds into the enclosure from a spool over the lid.
    c.polygon("263246", -22,-91, -9,-98, 14,-89, 3,-83)
    c.polygon("415065", -2,-90, 5,-104, 12,-101, 12,-89, 4,-85, edge=INK)
    c.line("6c8494", 6,-102, 10,-99, 10,-89)
    c.line(INK, -14,-106, -20,-107, -25,-105, -28,-99, -26,-93, w=2)
    c.line(RED, -14,-106, -20,-107, -25,-105, -28,-99, -26,-93)
    c.oval("713038", -13,-116, 3,-92, edge=INK)
    c.polygon(RED, -8,-115, 1,-112, 8,-108, 7,-90, -1,-88, -11,-93)
    c.line("ffb048", -8,-115, 2,-111, 6,-109, w=2)
    c.line("ffc567", -10,-112, 1,-107)
    c.line("ff813b", -11,-107, -2,-103)
    c.line("bc3629", -12,-100, -4,-96)
    c.line("802531", -9,-94, 0,-89)
    c.oval(PRINT_TOP, -6,-111, 11,-87, edge=INK)
    c.oval("ff953d", -5,-110, 9,-89)
    c.oval(RED, -3,-108, 8,-90)
    c.oval("9b332c", -1,-105, 7,-92)
    c.oval("252337", -1,-104, 6,-94)
    c.oval("76869a", 0,-102, 4,-95)
    c.oval(INK, 1,-101, 4,-97)
    c.line("ffd474", -4,-105, -3,-107, 1,-110, 4,-110)
    c.line("ff682e", 1,-92, 4,-92, 8,-96)
    if room.is_loop:
        travel = {}
        last = None
        for time,ms in sorted(production()):
            x = round(5 * sin(radians(4*360*ms/BUILD)))
            if x != last:
                travel[time] = x
                last = x
        room.timed("extrude", travel, lambda image,x: nozzle(Cel(image,219+x,56+round(x/2))))
    else:
        c = room.cel(219,56,("extrude",3.4,
            "0%,100%{transform:translate(-4px,-2px)}20%{transform:translate(2px,1px);animation-timing-function:steps(2)}"
            "35%{transform:translate(-2px,-1px)}50%{transform:translate(4px,2px)}"
            "60%{transform:translate(2px,1px)}70%{transform:translate(4px,2px)}80%{transform:translate(-2px,-1px)}"))
        nozzle(c)


def nozzle(c):
    c.polygon("222f44", -5,-7, 4,-3, 4,4, 1,6, -4,3, edge=INK)
    c.line("b3d4c8", -4,-6, 2,-3)
    c.rect("4d5d6a", -3,-3, 1,2)
    c.oval(INK, -3,-2, 1,2)
    c.rect("b4dbd8", -1,-1, 0,0)
    c.line("ff7735", -2,4, 1,5)
    c.rect(INK, -1,5, 0,7)
    c.rect("d5f2dc", -1,7, 0,7)
    c.line("fbb740", -1,8, -1,10)


def rose(room, x, y):
    c = room.cel(x,y)
    c.oval("975e47", -15,-6, 27,4)
    c.oval("b9714b", 10,-15, 39,-2)
    c.oval("704641", -8,-8, 27,1)

    def wag(image, pose):
        c = Cel(image, x, y)
        dx, dy = ((0, 0), (-3, -2), (2, 4))[pose]
        c.polygon("242637", 22,-17, 33,-15, 38,-17, 44+dx,-24+dy, 47+dx,-31+dy,
                  49+dx,-31+dy, 50+dx,-26+dy, 48+dx,-19+dy, 44,-13+dy//2, 37,-9,
                  28,-8, 22,-10, edge=INK)
        c.line("415166", 31,-14, 38,-15, 45+dx,-23+dy, 47+dx,-28+dy, w=2)
        c.line("768897", 39,-16, 44+dx,-22+dy)

    room.poses("tail", 4, {
        0:0, 5:1, 8:0, 11:2, 14:0, 17:1, 20:0, 23:2, 26:0,
        65:1, 68:0, 72:2, 75:0, 78:1, 82:0,
    }, wag)
    c = room.cel(x,y)
    c.polygon("232636",-9,-32,4,-41,16,-32,22,-28,31,-27,36,-23,37,-14,
        32,-7,21,-5,13,-6,5,-10,-9,-13,edge="171929")
    c.polygon("384051", 7,-36, 15,-32, 22,-27, 30,-26, 35,-22, 35,-16, 30,-20, 24,-21, 18,-20, 14,-16, 8,-18)
    c.polygon("556376", 14,-32, 22,-27, 30,-26, 34,-22, 27,-24, 23,-23, 16,-26)
    c.line("85919c", 20,-28, 24,-26, 28,-26)
    c.polygon("131a2b", 5,-25, 12,-25, 18,-17, 24,-15, 27,-8, 15,-7, 4,-12, -7,-10, -8,-21)
    c.polygon("202536", 20,-13, 26,-19, 31,-19, 34,-16, 32,-10, 27,-6, 24,-2, 16,-2, 15,-5, 19,-8, edge="16192a")
    c.line("434859", 21,-14, 25,-17, 30,-18, 33,-16)
    c.line("3a485e", 17,-4, 20,-6, 24,-5)
    c.polygon("293043", -12,-26, -2,-28, 5,-13, 2,-10, 0,-4, -4,0, -13,0, -15,-3, -13,-6, -9,-7, -9,-16, edge="141725")
    c.polygon("576578", -11,-24, -8,-23, -7,-10, -9,-6, -13,-4, -11,-6, -10,-16)
    c.line("768699", -13,-4, -10,-6, -7,-6)
    c.line("111724", -11,-1, -11,-3)
    c.line("111724", -8,-1, -8,-3)
    c.polygon("292b3a", -5,-27, 16,-29, 19,-22, 15,-16, 12,-9, 11,-4, 6,2, -3,2, -5,0, -4,-3, 0,-6, 2,-12, -4,-17)
    c.polygon("111927", 4,-20, 8,-14, 6,-3, -2,1, 5,1, 10,-4, 12,-11, 15,-16, 12,-17)
    c.polygon("434e62", 0,-21, 4,-17, 7,-18, 10,-21, 9,-14, 7,-9, 6,-5, 2,-4, 4,-9, 4,-15)
    c.line("67798a", -3,-2, 0,-4, 5,-4)
    c.line("647487", 3,-7, 5,-14)
    c.line("101825", -1,1, -1,-1)
    c.line("101825", 2,1, 2,-1)
    c.polygon("ad2c27", -13,-31, 14,-36, 17,-31, 12,-26, 3,-23, -7,-23, -12,-27, edge="161727")
    c.line(RED, -12,-29, -7,-26, 1,-25, 10,-27, 15,-30, w=2)
    c.line(ORANGE, -11,-29, -7,-27, 0,-26)
    c.rect("ffc361", 5,-28, 8,-25)
    c.oval("e7923b", 0,-25, 4,-20, edge="482c32")
    c.line("ffe589", 1,-23, 2,-24, 3,-24)
    room.poses("blink", 7, {0:0, 30:1, 32:0, 75:1, 77:0},
               lambda image,blink: rose_head(image, x, y, blink))


def rose_head(image, x, y, blink):
    c = Cel(image,x,y)
    c.polygon("272d41",-20,-44,-14,-50,-7,-53,4,-52,12,-48,18,-42,17,-34,
        10,-28,0,-26,-10,-28,-17,-33,edge="161a28")
    c.polygon("3c4659", -19,-44, -13,-50, -7,-52, 3,-51, 11,-48, 14,-44, 6,-45, 1,-43, -5,-40, -14,-38)
    c.polygon("687687", -16,-46, -11,-50, -6,-51, 2,-50, 7,-48, -2,-48, -8,-46)
    c.line("99a7ad", -12,-49, -7,-51, -3,-51)
    c.polygon("151c2c", -20,-45, -23,-43, -24,-36, -21,-32, -17,-31, -15,-36, -15,-45, edge="171723")
    c.line("4a5565", -22,-42, -21,-37)
    c.polygon("141a28", 5,-45, 10,-49, 15,-48, 21,-44, 24,-40, 22,-35, 18,-30, 14,-30, 9,-36, edge="141522")
    c.polygon("313748", 7,-44, 10,-48, 16,-46, 22,-41, 21,-36, 18,-33, 11,-37)
    c.polygon("566174", 8,-46, 11,-47, 16,-45, 20,-41, 15,-42, 10,-41)
    c.line("6d7e8b", 11,-47, 14,-46, 18,-43)
    c.line("131a28", 9,-39, 12,-34, 17,-31)
    c.polygon("182030", -17,-41, -12,-40, -8,-37, -1,-42, 4,-41, 8,-37, 5,-30, -4,-28, -14,-34)
    c.line("77818d", -15,-44, -12,-45, -10,-44)
    c.line("768493", -4,-45, 0,-46, 3,-45)

    for a,b in ((-14,-41),(-2,-42)):
        if blink:
            c.line("10151e", a-2,b, a,b+1, a+2,b, w=2)
        else:
            c.oval("0a101b", a-2,b-2, a+2,b+3)
            c.line("bf7951", a-1,b+2, a+1,b+2)
            c.rect("ffefcb", a-1,b-1, a,b)

    c.polygon("090e1d", -17,-35, 1,-35, 0,-29, -7,-26, -14,-27, -18,-31)
    c.polygon("d23c39", -15,-31, -9,-30, -8,-27, -10,-24, -14,-24, -16,-26, edge="261c2b")
    c.line("ff8674", -14,-28, -14,-26, -12,-25, -10,-26)
    c.line("802839", -12,-30, -12,-28)
    c.polygon("414d60", -20,-38, -13,-39, -7,-38, -3,-35, -3,-33, -7,-31, -13,-31, -18,-30, -21,-32, edge="161b29")
    c.polygon("5d6978", -18,-37, -13,-38, -8,-37, -6,-35, -11,-35, -17,-34)
    c.oval("101625", -21,-38, -11,-32)
    c.line("80909c", -19,-36, -17,-37, -14,-37)
    c.rect("0d1120", -10,-33, -10,-33)
    c.rect("0d1120", -8,-34, -8,-34)
    c.rect("0d1120", -7,-32, -7,-32)


def ball(room, x, y):
    c = room.cel(x,y)
    c.oval("905343", -7,-4, 9,1)
    c.oval("d2a61a", -7,-13, 6,0, edge=INK)
    c.oval("f7da16", -6,-12, 4,-2)
    c.line("ffffb1", -6,-10, -3,-9, -2,-6, -3,-4, -5,-3)
    c.line("ffffad", 5,-9, 2,-7, 1,-5, 2,-2)
    c.line("fff289", -3,-11, 0,-11)


def ladderback(room, x, y):
    c = room.cel(x,y)
    c.polygon("aa674a", -33,-16, -2,-30, 38,-12, 1,3)
    for a,b in [(-29,-15),(0,-28),(30,-15),(0,0)]:
        c.box(a,b,4,4,30,"93573c","6c3531","412333")
    c.box(0,-25,32,32,5,"764134","7b4231","512d32")
    c.box(0,-30,32,32,4,"f3ce91","c68154","a45d41")
    c.line("ffeda8", -31,-49, 0,-33, 30,-48)
    for a in (-31,-1):
        b = -45-(a+31)//2
        c.polygon("512b2d", a-2,b, a-6,b-35, a-4,b-37, a,b-36, a+3,b-2, edge=INK)
        c.line("ba7742", a-5,b-35, a-2,b-4)
    for j in range(3):
        k = j*10
        c.polygon("663730", -35,-81+k, -3,-97+k, -2,-90+k, -34,-74+k, edge=INK)
        c.line("b47647", -34,-80+k, -5,-95+k)
        c.line("955038", -33,-78+k, -5,-92+k)


def dining_table(room):
    c = room.cel()
    c.polygon("ac6744", 76,126, 147,90, 235,130, 162,168)
    c.polygon("8a5041", 85,126, 147,93, 223,128, 162,163)
    for x,y in [(80,125),(145,91),(225,129),(162,166)]:
        c.box(x,y,7,7,41,"764433","753c30","402735")
        c.line("9b5537", x-5,y-13, x-5,y-4)
        c.line("bd6a3d", x-6,y-21, x-6,y-14)
    c.box(162,138,84,64,12,"562814","4b2217","39201a")
    c.box(164,134,92,72,6,"814026","612b17","3f241d")
    c.line("bf7044", 74,83, 164,129, 234,94)
    c.line("945635", 74,86, 164,132)
    c.line("4a282c", 166,131, 234,97)
    c.line("d88646", 74,82, 164,128)
    c.line("6a3e36", 234,91, 144,46, 74,81)
    rng = Random(14)
    for i in range(1,35):
        y = 82 - i
        x = 73 + i * 2
        s = rng.randrange(0,68,2)
        w = rng.randrange(20,90-s,2)
        c.line(rng.choice(("985832","ae6837","70321e","984d29")),x+s,y+s//2,x+s+w,y+(s+w)//2)
    for i in (17,34,51,68):
        c.line("592f32", 73+i,82-i//2, 162+i,127-i//2)
    c.polygon("613532", 78,80, 140,50, 205,82, 146,112)
    c.oval("5e3533", 173,83, 213,101)


def mat(room):
    c = room.cel(148,116)
    c.box(0,0,72,56,1,"1f62a6","144077","0b3351")
    c.line("7bb4cc", -70,-37, -16,-64, 54,-29, 0,-2, -70,-37)
    for i in range(4,70,6):
        c.line("377cbd", -i,-i//2-2, 52-i,-i//2-28)
    for i in range(6,54,6):
        c.line("3175b8", i,-i//2-2, i-68,-i//2-36)
    for i in range(2,69,2):
        c.line("a2d2d6",-i,-i//2-2,-i+(3 if i%10==0 else 1),-i//2-(4 if i%10==0 else 3))
    c.line("94cad6", 1,-6, 13,-12, 2,-18, -10,-12, 1,-6)
    c.line("94cad6", -6,-11, 6,-16)
    c.line("94cad6", -5,-10, 5,-15)
    c.line("b2e1df", 1,-9, 8,-12)
    c.polygon("174580", -52,-41, -41,-47, -13,-34, -24,-27)
    c.polygon("174580", -41,-49, -30,-55, -1,-41, -12,-35)


def tabletop_prints(room):
    for x,y,lean in [(100,81,5),(113,74,2)]:
        c = room.cel(x,y)
        c.polygon("294561", -2,1, 6,-3, 30,9, 22,14)
        c.box(21,12,22,8,2,"7a8191","343342","222633")
        c.line("ccd0c9", 1,-1, 20,8)
        for u,v in ((9,0),(16,4)):
            c.oval("c1c8d0", u-2,v, u+2,v+2)
            c.oval("262b36", u-2,v-1, u+2,v+1)
            c.line("141829", u-1,v, u+1,v)
        # The two trials have the same mounting holes and different fork angles.
        dx, dy = lean, lean//2
        c.polygon("343744", 20,11, 20+dx,3+dy, 23+dx,2+dy, 24,7, 27,6,
                  26+dx,1+dy, 29+dx,dy, 29,8, edge="101829")
        c.line("b7c3cf", 20+dx,3+dy, 22+dx,2+dy)
        c.line("b7c3cf", 26+dx,1+dy, 28+dx,dy)
        c.line("7b8795", 21+dx,4+dy, 21,9)
        c.line("656d7e", 27+dx,2+dy, 27,6)
    # A little white elbow with a blue collar and its tube.
    c = room.cel(150,88)
    c.oval("294c75", -10,-4, 22,5)
    c.line("194267", 13,1, 21,-3, 23,-7, 23,-9, 19,-13, 10,-15, 8,-17, w=4)
    c.line("f3d5a8", 13,0, 21,-4, 23,-8, 23,-10, 19,-14, 10,-16, 8,-18, w=3)
    c.line("fffde3", 13,-1, 21,-5, 23,-9, 21,-12, 19,-13, 10,-16, 8,-18)
    c.polygon("d4ced0", -7,-9, 0,-11, 14,-5, 14,1, 7,3, -7,-2, edge=INK)
    c.polygon("fff9da", -6,-8, 0,-10, 13,-4, 9,-2)
    c.oval("267d9d", 7,-7, 14,1, edge=INK)
    c.oval("5eecdc", 8,-6, 14,0)
    c.oval("e3d2b2", 11,-5, 15,-1, edge="315268")
    c.polygon("bbbcc1", -9,-18, 0,-18, 1,-6, -3,-4, -9,-6, edge=INK)
    c.line("fffddd", -7,-16, -7,-8, w=3)
    c.oval("fff6d1", -11,-19, 2,-12, edge=INK)
    c.oval("72dade", -10,-21, 1,-15, edge=INK)
    c.oval("245072", -8,-20, -2,-17)
    c.line(IVORY, -8,-16, -5,-16)
    # Pencil with an eraser on the edge of the mat.
    c = room.cel(105,94)
    c.line("331f2e", 0,2, 25,14, w=4)
    c.line("ff8025", 0,0, 25,12, w=3)
    c.line("ffd560", 3,0, 21,9)
    c.line("f64429", 0,0, 2,1, w=3)
    c.line("ffdeaa", 23,10, 27,13, w=2)
    c.line(INK, 27,13, 29,14)
    # Orange-handled flush cutters.
    c = room.cel(164,102)
    c.polygon("432534", -5,6, -3,-4, 22,-4, 0,10)
    c.line(INK, 0,3, 12,-5, 19,-6, w=5)
    c.line(RED, 0,3, 12,-5, 18,-6, w=3)
    c.line(ORANGE, 4,0, 12,-5, 16,-6)
    c.line(INK, 0,3, 10,2, 20,-3, w=4)
    c.line(RED, 0,3, 10,2, 20,-3, w=2)
    c.polygon("a9b2ad", -7,2, 0,-1, 5,2, -5,9, -2,4, edge=INK)
    c.oval("c6c8b6", -2,0, 3,5, edge=INK)
    c.rect(IVORY, 0,2, 1,3)


def presenter(room):
    c = room.cel(82,49)
    c.polygon("334056", 5,5, 18,5, 26,11, 23,26, 9,22, edge=INK)
    c.line("809498", 11,6, 18,7, 23,12)
    c.line("18273b", 9,16, 17,20, 24,18)
    torso(room,82,49)
    c = room.cel(82,49)
    c.polygon("2d3b55", -18,18, -18,33, -8,41, 13,41, 19,32, edge=INK)
    c.polygon("30415b", -17,31, -12,33, 5,34, 16,40, 12,47, -8,46, -15,41, edge=INK)
    c.line("607b90", -13,34, 3,35, 14,41)
    c.polygon("24384b", -7,41, 6,44, 13,45, 20,59, 7,62, -1,55, edge=INK)
    dining_table(room)
    mat(room)
    tabletop_prints(room)
    room.poses("show", 7, {
        0:0, 8:1, 11:2, 14:3, 18:4, 35:3, 55:4, 66:3, 69:2, 72:1, 75:0,
    }, raised_arm)
    face(room,82,32, talking=True)
    pointing_hand(room)


# The fingertip points into the gap between the two models.
POINT = """
.....llllllllll
...lllllllllfffff
lllllfffffffffffff
lllfffffffffffffff
lffffffffmmmmmmmm
ffffffffmm
fffffffmmff
ffffffffffm
ffffffffmm
.mmmmmmmm
"""
REST = """
.......mmmmmm
.....mmmmfffff
...mmmmffffffff
..mmmmfffffffff
..mmmmmmmmmffff
..mmmmmmfffffff
..mmmmmmfffffff
..mmmmfffffffff.........llllllllll
..mmfffffffffff.....llllllffffffff
..mmffffffffffff.llllfffffffffffff
..mmffffffffffffffffffffffffffffff
..mmffffffffffffffffffffffffffmmmm
...mmfffffffffffffffffffffffffmmm
...mmffffffffffffffffffffffmmmm
....mmffffffffffffffffffffmmmm
.....mmfffffffffffffffmmmm
......mmmffffffffffmmmms
.......mmmmfffffmmmm
.........mmmmmmmmm
...........sssss
"""


def pointing_hand(room):
    image = room.cel().image
    arm = Image.new("RGBA", SIZE)
    stamp(arm, 64, 68, REST)
    stamp(arm, 90, 73, POINT)
    stamp(arm, 84, 75, WATCH)
    ink(image, arm)
    patch(image, 61, 56, NEAR_SLEEVE)


HOLD = """
.....llllll
...llllllllff
..lllfffffffff
.llfffffffffff
.lfffffffmmmmm
llfffffm
lffffff
lffffff
ffffffm....llll
ffffffmmlllllfff
ffffffllllllllff
mfffffffffffffff
mfffffffffffmmmm
.mfffffffffmmm
.mmmfffffmmmmm
..mmmmmmmmms
"""
ELBOW = """
....lllllllll
...lllllfffffffff
...lllfffffffffffff
..mmmffffffffffffffff
.mmmffffffffffffffffff
.mmmffffffffffffffffff
.mmfffffffffffffffffff
.mmfffffffffffffffffff
...mmmmfffffffffffffmm
......mmmmffffffffmmm
.........mmmmmmmmmmm
.............sssss
"""


def held_part(image, x, y):
    c = Cel(image,x,y)
    # The print is held upside down, open end toward the tube.
    c.polygon(PRINT_BASE, 0,-26, 28,-33, 41,-30, 43,-27, 12,-17, -1,-22, edge=INK)
    c.polygon(PRINT_TOP, 0,-26, 27,-34, 41,-30, 11,-21, edge=INK)
    c.line(PRINT_LIGHT, 2,-26, 27,-33, 38,-30)
    c.line("ff8e54", 14,-22, 38,-29)
    c.line(RED, 13,-19, 27,-23)
    for u, v in ((14,-26),(26,-29)):
        c.oval(PRINT_LIGHT, u,v, u+5,v+2)
        c.oval(PRINT_BASE, u,v-1, u+5,v+1)
        c.line(INK, u+1,v, u+3,v)
    c.polygon(PRINT_SIDE, 25,-25, 43,-30, 43,-12, 37,-10, 36,-21, 33,-20,
              32,-8, 26,-6, edge=INK)
    c.polygon(RED, 27,-24, 41,-28, 41,-25, 34,-23, 31,-21, 30,-10, 27,-8)
    c.line(PRINT_LIGHT, 26,-24, 41,-29)
    c.line(PRINT_TOP, 38,-24, 38,-13)
    c.line(PRINT_LIGHT, 27,-21, 27,-11)
    c.line(PRINT_BASE, 31,-9, 32,-21, 36,-22, 37,-13)
    c.line(PRINT_SIDE, 27,-16, 31,-17)


def raised_arm(image, lift):
    x, y = (124,123,122,120,118)[lift], 63-lift
    held_part(image, x, y)

    # The part and the grip share an anchor. Only the span from wrist
    # to elbow changes as the print comes closer to the shoulder.
    wrist, elbow = y-17, 61-lift//3
    arm = Image.new("RGBA", SIZE)
    stamp(arm, 97, elbow-6, ELBOW)
    for row in range(wrist, elbow+5):
        t = (row-wrist)/(elbow+4-wrist)
        center = round((x+2)*(1-t) + 115*t)
        radius = 5 + (t > .34) - max(0, row-elbow-1)
        skin = "m" if row >= elbow+3 else "f"
        light = "ll" if row < elbow-4 else skin*2
        stamp(arm, center-radius, row, light + skin*(radius*2-4) + "mm")
    stamp(arm, x-5, y-31, HOLD)
    ink(image, arm)
    patch(image, 86, 48, FAR_SLEEVE)


def camera(room):
    c = room.cel(212,91)
    c.polygon("462329", -17,10, -2,5, 16,2, 24,-7, 10,-11, -8,-2)
    for a,b in ((-12,-7),(-13,10),(13,3)):
        c.line("151a2c", 0,-20, a,b, w=5)
        c.line("565567", -1,-20, a-1,b, w=2)
        c.oval("1d1c2e", a-3,b-2, a+3,b+2)
        c.line("8b8180", a-1,b-1, a+1,b-1)
    c.rect(INK, -4,-35, 4,-11)
    c.rect("767889", -3,-30, -2,-12)
    c.oval("743833", -6,-22, 6,-14, edge=INK)
    c.oval(RED, -6,-23, 6,-18, edge=INK)
    c.line("ffbf68", -4,-20, -2,-19, 1,-19)
    c.line(INK, 0,-20, -13,-17, w=3)
    c.rect("555365", -18,-19, -11,-15, edge=INK)
    # Lens at the left, monitor folded out to the right.
    c = room.cel(215,91)
    c.polygon("323749", -32,-53, -14,-44, -13,-28, -32,-35, edge=INK)
    c.oval("1c2034", -36,-54, -23,-34, edge=INK)
    for i in range(0,10,3):
        c.line("5b6777", -30+i,-53+i//2, -25+i,-49+i//2, -24+i,-41+i//2, -26+i,-35+i//2)
    c.line("c9c2a7", -33,-52, -31,-53, -27,-51)
    c.line(RED, -31,-49, -29,-47, -28,-42, -30,-36, w=2)
    c.oval("303349", -37,-53, -27,-35, edge=INK)
    c.oval("0f172b", -36,-51, -29,-37)
    c.oval("1d5365", -35,-49, -31,-39)
    c.line("95e3e5", -34,-47, -34,-44)
    c = room.cel(212,91)
    c.box(-5,-23,14,23,22,"586272","34384b","1e2336")
    c.line("929ea4", -17,-52, 4,-62, 16,-56)
    c.polygon("444e60", -5,-46, -7,-52, -4,-56, 2,-59, 8,-57, 8,-51, edge=INK)
    c.polygon("1b1e30", -4,-51, 5,-55, 5,-50, -4,-46, edge=INK)
    c.line("596675", -3,-50, 2,-53)
    c.oval("211e2b", -16,-56, -10,-52, edge=INK)
    c.line("838990", -15,-55, -12,-55)
    c.polygon("3b4150", -7,-43, 11,-52, 11,-36, -7,-27, edge=INK)
    c.polygon("111c2e", -5,-42, 8,-48, 8,-37, -5,-30)
    for i in range(3):
        c.oval("818489", 12,-51+5*i, 14,-49+5*i)
    c.polygon("3c4659", 14,-52, 40,-46, 40,-29, 14,-34, edge=INK)
    c.polygon("a9d4cc", 16,-49, 38,-44, 38,-32, 16,-36, edge=INK)
    c.polygon("155188", 17,-38, 22,-42, 26,-42, 27,-35, 17,-37)
    c.oval(SKIN, 19,-47, 26,-40, edge="955648")
    c.rect(INK, 23,-44, 23,-43)
    c.rect(INK, 25,-44, 25,-43)
    c.line(BLUSH, 26,-40, 30,-41, w=2)
    c.line(PRINT_BASE, 28,-41, 35,-40, 35,-36, w=2)
    c.line(PRINT_BASE, 32,-40, 32,-37, w=2)
    c.line(PRINT_TOP, 28,-42, 35,-41)
    c.line(RED, 32,-40, 32,-37)
    c.line("ccd3ae", 15,-51, 39,-45)
    c = room.cel(212,91,("record",2.6,"0%,100%{opacity:1}55%{opacity:.45}"))
    c.oval("ff482e", -17,-48, -14,-45)
    c.line("ffac35", -16,-47, -15,-47)
    c.rect("ff3622", 18,-47, 19,-46)


def curled_body(c, breath=0):
    c.oval("aa6849", -31,-18, 36,10)
    c.oval("774646", -23,-8, 28,9)
    c.y -= breath
    c.polygon("202436",-30,-11,-27,-20,-19,-25,-10,-25,2,-20,13,-19,
        22,-12,21,0,10,6,-8,4,-22,0,-29,-6,edge="131425")
    c.polygon("363c50", -29,-11, -26,-19, -20,-23, -11,-24, 4,-19, 11,-18, 15,-13, 0,-11, -19,-7)
    c.polygon("505e6b", -26,-18, -19,-23, -12,-23, 2,-18, -12,-19, -21,-14)
    c.line("7a8891", -22,-21, -17,-23, -12,-23)
    c.polygon("2a2b3e", -11,-10, -2,-12, 8,-9, 4,-7, -10,-4)
    c.polygon("181b2f", -27,-8, -17,-14, -4,-11, 4,-6, 1,-2, -11,-2, -19,-2)
    c.line("424a5d", -23,-11, -18,-13, -12,-13, -6,-10)
    c.y += breath
    c.polygon("262c3d",-27,-16,-26,-9,-18,-4,2,1,13,0,13,3,5,6,-10,6,-20,3,-29,-3,-32,-9,
        -32,-14,-28,-19,edge="1a1d2e")
    c.line("505a6b", -29,-16, -30,-12, -27,-6, -21,-2, -6,3, 1,3)
    c.polygon("2f3548", 5,-6, 23,-3, 29,3, 29,6, 24,8, 16,5, 6,7, 4,4, edge="17192a")
    c.line("5e6874", 16,3, 24,4, 27,6)
    c.line("111322", 23,7, 22,5)
    c.line("111322", 26,7, 25,5)


def collar(c):
    c.polygon("9e2730", -2,-14, 4,-20, 13,-21, 18,-18, 4,-6, -1,-8, edge="252435")
    c.line(RED, -1,-11, 2,-18, 10,-20, w=2)
    c.line(ORANGE, 0,-12, 2,-17, 5,-18)


def sleepy_head(c, eyes=0, ear=0):
    c.polygon("1f2538",3,-19,9,-24,20,-25,29,-21,32,-14,31,-9,34,-6,33,-2,26,1,
        16,0,10,-2,3,-9,edge="121725")
    c.polygon("384255", 5,-18, 11,-23, 20,-24, 28,-20, 30,-15, 24,-17, 20,-14, 15,-14, 12,-10, 5,-12)
    c.polygon("636e7a", 10,-21, 17,-23, 23,-22, 27,-19, 20,-20, 15,-18)
    c.line("8d9aa1", 13,-22, 17,-23, 20,-23)
    ex, ey = c.points((10,-21))[0]
    flap = Cel(c.image, ex-10, ey+21+ear)
    flap.polygon("171a2c", 10,-21, 15,-19, 16,-12, 10,-4, 5,-3, 0,-8, 1,-16, edge="101421")
    flap.polygon("30374b", 12,-20, 15,-16, 13,-10, 8,-6, 3,-8, 2,-15)
    flap.polygon("50586d", 11,-20, 13,-17, 7,-14, 4,-10, 3,-15)
    c.line("5d6d80", 17,-12, 19,-14, 22,-14)
    c.line("78818a", 27,-15, 29,-15)
    if eyes:
        for cx,cy in c.points((20,-9,29,-11)):
            eye = Cel(c.image,cx,cy)
            if eyes == 1:
                eye.line("080e1b", -2,0, 2,0, w=2)
                eye.line("d69b6a", -1,1, 0,1)
            else:
                eye.oval("080e1b", -2,-2, 2,2)
                eye.line("c8895b", -1,2, 1,2)
                eye.line("fff1c9", 0,-1, 1,-1)
                eye.line("7d6352", 0,0, 0,0)
    else:
        c.line("101220", 17,-10, 19,-8, 22,-8, 23,-9, w=2)
        c.line("0e1320", 27,-11, 28,-10, 30,-10)
    c.polygon("3e4659", 18,-5, 22,-7, 26,-9, 32,-8, 36,-4, 34,0, 28,1, 21,0, edge="181a29")
    c.line("607082", 24,-7, 27,-8, 32,-7)
    nose = Cel(c.image, *c.points((32,-4))[0])
    nose.oval("0c1220", -4,-3, 4,2)
    nose.line("839198", -1,-2, 2,-2)
    c.rect("111523", 25,-4, 25,-4)
    c.rect("111523", 23,-3, 23,-3)


def nap(room):
    curled_body(room.cel(90,128))
    c = room.cel(90,128,("dream",4.6,
        "0%,100%{transform:translateY(0)}32%{transform:translateY(-1px)}"
        "52%{transform:translateY(-2px)}62%{transform:translateY(-1px)}77%{transform:translateY(0)}"))
    collar(c)
    sleepy_head(c)


class LiftedHead(Cel):
    """Pitch the whole skull about the base of the ear before snapping to pixels."""

    def __init__(self, image, x, y, lift):
        super().__init__(image, x-round(lift**2/32), y-lift)
        angle = radians(lift * 1.2)
        self.cos, self.sin = cos(angle), sin(angle)

    def points(self, xy):
        return [(self.x + 12 + round((x-12)*self.cos + (y+16)*self.sin),
                 self.y - 16 + round((y+16)*self.cos - (x-12)*self.sin))
                for x,y in zip(xy[::2],xy[1::2],strict=True)]


def sleeping_body(image, breath):
    body = Image.new("RGBA", (80,64))
    c = Cel(body,39,50)
    curled_body(c,breath)
    c.polygon("161d31", 4,-14, 16,-13, 24,-5, 32,-5, 36,-3, 36,0,
              34,2, 19,2, 9,1, 4,-4, edge="101526")
    c.line("434f67", 22,-3, 29,-4, 34,-3, 35,-1)
    c.line("101423", 31,1, 32,-1)
    c.polygon("282f44", 1,-16, 14,-18, 21,-11, 22,-4, 29,0, 31,3, 30,6,
              27,8, 22,8, 18,6, 9,7, 3,5, -1,1, edge="121827")
    c.polygon("394357", 8,-2, 14,-4, 20,-3, 25,1, 29,2, 29,4, 25,3, 20,4, 15,2)
    c.line("687889", 15,0, 21,2, 25,1, 28,2)
    c.line("101625", 24,7, 24,5)
    c.line("101625", 27,7, 27,5)
    image.alpha_composite(body.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (140,94))


def snore(image, rise):
    if not rise:
        return
    small = "wwww\n..w\n.w\nwwww"
    large = "wwwwww\n....ww\n...ww\n..ww\n.ww\nwwwwww"
    patch(image, 140-rise//2, 136-rise, small if rise < 5 else large)
    if rise >= 9:
        patch(image, 140, 144-rise, small)


def doze(room):
    # One sleeping breath per four seconds, skipping the one where Rose wakes.
    breaths = {0:1}
    snores = {0:0}
    rests = {0:(0,0,0)}
    for start in (-800,3200,7200,15200,19200,23200):
        for ms,height in ((0,0),(560,1),(1120,2),(2000,1),(2640,0)):
            if 0 <= start+ms < CYCLE*1000:
                breaths[start+ms] = height
                rests[start+ms] = (height//2,0,0)
        if start in (-800,15200,19200):
            for ms,rise in ((2200,1),(2320,2),(2440,4),(2560,6),(2680,8),(2840,10),(3040,11),(3280,0)):
                snores[start+ms] = rise
    room.timed("breathe", breaths, sleeping_body)

    def raise_head(image, pose):
        lift, eyes, ear = pose
        frame = Image.new("RGBA", (80,64))
        c = Cel(frame,39,50)
        head = LiftedHead(frame,39,50,lift)
        back = c.x - head.x
        c.polygon("242d41", -4,-17, 1-back,-20-lift, 14-back,-22-lift,
                  25-back,-6-lift, 22,-9, 21,-4, 17,-2, 3,-4)
        c.polygon("3c495e", 12-back,-8-lift, 24-back,-6-lift, 21,-7, 18,-5,
                  15,-8, 12,-4, 13,-9)
        c.line("636f81", 24-back,-6-lift, 20,-9, 19,-6)
        band = -9 - lift//4
        c.polygon("962731", -2,band-6, 4,band-10, 21-back,band-6, 21-back,band-2,
                  13-back,band+2, 8-back,band+2, 1,band-2, edge="151929")
        c.line(RED, 1,band-5, 6,band-2, 14-back,band, 20-back,band-3, w=2)
        c.line(ORANGE, 13-back,band-1, 18-back,band-3)
        c.oval("fcb548", 16-back,band-2, 19-back,band+2, edge="4a3540")
        c.line("ffec8b", 17-back,band, 18-back,band-1)
        sleepy_head(head, eyes, ear)
        image.alpha_composite(frame.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (140,94))

    # Lift in pixels, eyelids (closed, half, open), ear lag.
    wake = {
        160:(0,1,0), 240:(0,2,0),
        320:(1,2,0), 380:(2,2,0), 420:(3,2,0), 460:(5,2,1),
        500:(7,2,1), 540:(9,2,1), 580:(11,2,1), 620:(12,2,1),
        660:(13,2,1), 720:(14,2,1), 800:(14,2,0), 920:(13,2,0),
        1760:(13,1,0), 1800:(13,0,0), 1880:(13,2,0),
        2720:(12,2,0), 2800:(11,2,0), 2860:(10,2,0), 2920:(9,1,0),
        2960:(8,1,0), 3000:(7,1,0), 3040:(6,0,0), 3100:(5,0,0),
        3160:(4,0,0), 3220:(3,0,0), 3280:(2,0,0), 3360:(1,0,0), 3480:(0,0,0),
    }
    rests.update({TRY+OFF+ms:pose for ms,pose in wake.items()})
    room.timed("rose", rests, raise_head)
    room.timed("snore", snores, snore)


def power(image, off):
    if not off:
        board_lights(image)
        return

    c = Display(image,133,38)
    c.polygon("060c1b", 0,0, 37,0, 37,23, 0,23)
    c.polygon("0d172b", 0,0, 21,0, 4,23, 0,23)
    c.line("16213a", 25,1, 10,22)
    c = Cel(image,171,97)
    c.polygon("080f21", -9,-6, 5,-13, 7,-13, 15,-9, -1,-1)
    c = Cel(image,239,125)
    c.polygon("080e1e", -39,-98, -28,-93, -28,-86, -39,-91)
    c.polygon("080d1d", -33,-88, -5,-74, -5,-36, -33,-50, edge="060819")
    c.line("111d34", -31,-85, -7,-73, -7,-47, w=2)
    c.line("15213a", -31,-80, -7,-68)
    c.polygon("12203b", -31,-56, -22,-60, -6,-52, -6,-47, -12,-44)
    c.polygon("080f20", -28,-55, -21,-58, -12,-54, -12,-50, -19,-47, -28,-51)
    c.line("1a2744", -27,-55, -21,-57, -13,-54)
    c.line("0e1427", -9,-35, -6,-34, w=2)


def workstation(room):
    floor(room)
    case(room)
    soda_machine(room)
    if not room.is_loop:
        board_lights(room.cel().image)
    printer(room)
    desk(room)
    at_desk(room)
    if room.is_loop:
        room.timed("power", {0:0, OFF:1, ON:0}, power, start=TRY)
        doze(room)
    else:
        rose(room,170,153)
    ball(room,136 if room.is_loop else 145,156)


def build():
    room = Room("desk")
    workstation(room)
    room.write()
    room.share()
    room = Room("loop")
    workstation(room)
    room.write()

    room = Room("table")
    floor(room)
    planter(room,244,114)
    ladderback(room,78,111)
    presenter(room)
    camera(room)
    nap(room)
    ball(room,133,151)
    room.write()


if __name__ == "__main__":
    build()
