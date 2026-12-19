#!/usr/bin/env python3
"""Draw the two rooms on the front page. Run with Python 3 and Pillow.

One pixel grid, a light from the left and a two-across, one-up projection.
Rigid objects move in whole pixels. Jointed gestures use a strip of poses.
"""

import base64
from io import BytesIO
from pathlib import Path
from random import Random

from PIL import Image, ImageDraw


OUT = Path(__file__).resolve().parents[2] / "site" / "art"
SIZE = (288, 196)
INK = "262334"
STEEL = "41445b"
RED = "f04c27"
ORANGE = "ff8535"
BLUE = "3badc2"
MINT = "8aebe4"
IVORY = "fff4cc"
SKIN = "ffbc82"
LIGHT = "ffdb9b"
BLUSH = "ee8659"
SHADE = "bf5a43"


class Cel:
    """A local pixel grid. Coordinates come in x,y pairs for each stroke."""

    def __init__(self, image, x, y):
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
        self.layers = []

    def cel(self, x=0, y=0, motion=None):
        if motion or not self.layers or self.layers[-1][1]:
            self.layers.append(([Image.new("RGBA", SIZE)], motion))
        return Cel(self.layers[-1][0][0], x, y)

    def poses(self, key, seconds, cues, draw):
        """Each cue selects a whole pose, including the hand and anything it carries."""
        images = [Image.new("RGBA", SIZE) for _ in range(max(cues.values()) + 1)]
        for index, image in enumerate(images):
            draw(image, index)
        self.layers.append((images, (key, seconds, cues)))

    def share(self):
        still = Image.new("RGBA", SIZE)
        for poses, _ in self.layers:
            still.alpha_composite(poses[0])
        still = still.resize((SIZE[0] * 3, SIZE[1] * 3), Image.Resampling.NEAREST)
        social = Image.new("RGB", (1200, 630), "#f8f6ef")
        social.paste(still, ((1200 - still.width) // 2, (630 - still.height) // 2), still)
        target = OUT.parent / "thumbs" / "studio.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        social.save(target, optimize=True)

    def write(self):
        name = self.name
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" class="studio-art studio-{name}" viewBox="0 0 288 196">']
        style = []
        for poses, motion in self.layers:
            left, top, right, bottom = zip(*(pose.getbbox() for pose in poses))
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
        style.append('.is-paused .studio-art image,.studio-art.is-paused image{animation-play-state:paused}')
        style.append('@media(prefers-reduced-motion:reduce){.studio-art image{animation:none!important}}')
        parts.insert(1, '<style>' + ''.join(style) + '</style>')
        parts.append('</svg>')
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / f"{name}.svg").write_text('\n'.join(parts) + '\n')


def floor(room):
    c = room.cel()
    rng = Random(2026)
    c.polygon("e4dace", 4,122, 143,54, 284,122, 146,193, 136,193)
    c.polygon("d8c9b8", 8,120, 143,52, 280,120, 144,191)
    c.box(144,187,136,136,7,"ebbc83","955237","613c38")
    c.line("d78c55", 10,115, 143,181)
    c.line("c07647", 10,116, 143,182)
    c.line("b56b45", 145,181, 278,115)
    c.line("6e3f33", 10,117, 143,183)
    c.line("ffcc84", 10,113, 143,179)
    oak = ["f3ca8a","edb474","f7c684","eeb873","f7c988","ffc982","ebba7d"]
    for i in range(0,136,8):
        a, b = 144-i, 179-i//2
        t = 1
        while t < 135:
            e = min(t+rng.randrange(12 if t == 1 else 38, 76, 2), 135)
            x, y = a+t, b-t//2
            w = e-t
            c.polygon(rng.choice(oak), x-7,y-4, x-1,y-1, x+w-1,y-w//2-1, x+w-7,y-w//2-4)
            c.line("c88354", x-7,y-4, x+w-7,y-w//2-4, x+w-1,y-w//2-1)
            c.line("ffda8e", x,y-1, x+w-2,y-w//2)
            if w > 12:
                for _ in range(w//10):
                    s = rng.randrange(1, w-8, 2)
                    u = rng.randrange(4, 11, 2)
                    k = rng.choice([2,4])
                    c.line(rng.choice(["e6a463","ffd794","f5bf7c"]), x+s-k,y-s//2-k//2-1, x+s+u-k,y-(s+u)//2-k//2-1)
            t = e
    c.line("ffe19c", 10,112, 144,179, 278,112)
    for i in (18,50,84,116):
        c.line("633936", 144-i,181-i//2, 144-i,185-i//2)
        c.line("4e3035", 144+i,181-i//2, 144+i,185-i//2)


def planter(room, x, y):
    c = room.cel(x, y)
    c.oval("ae674c", -14,-5, 20,5)
    c.polygon("c76d4a", -12,-19, 12,-19, 9,-3, 6,0, -6,0, -10,-4, edge=INK)
    c.polygon("f8ac67", -10,-17, 4,-16, 2,-2, -6,-2, -9,-5)
    c.line("ffdc8a", -8,-13, -7,-6, -5,-4, w=2)
    c.oval("df8050", -13,-22, 13,-12, edge=INK)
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
        c.polygon("206156", a,b, m-5*s,n-3, X-s,Y, X+2*s,Y+1, m+5*s,n+5, edge=INK)
        c.polygon("45a65b", a,b-1, m-4*s,n-3, X,Y+1, m,n+1)
        c.line("b7d85c", a,b-2, m-s,n-2, X-s,Y+2)
        c.line("268060", a+s,b-1, m+4*s,n+3)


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
    c.box(174,110,82,56,5,"efad62","ce7644","884934")
    c.line("ffdf89", 94,64, 174,104, 228,77)
    c.line("ffaf5b", 94,66, 173,105)
    c.polygon("b26b40", 100,65, 146,42, 224,79, 176,102)
    c.polygon("784340", 109,72, 149,92, 149,96, 109,76)
    laptop(room)
    phone(room)
    c = room.cel(22,-10)
    # Mug.
    c.oval("63393b", 177,90, 192,96)
    c.oval(RED, 186,84, 194,91, edge=INK)
    c.oval("c6763c", 188,86, 192,89, edge=INK)
    c.polygon("c33526", 178,82, 189,82, 188,92, 185,94, 181,94, 178,92, edge=INK)
    c.rect(RED, 179,84, 185,92)
    c.line("ff9454", 180,85, 180,91)
    c.oval("72342c", 178,80, 189,85, edge=INK)
    c.line("ffde91", 179,83, 181,84, 186,84, 188,83)
    c = room.cel(204,69,("steam",2.7,"0%,100%{opacity:0}20%{opacity:.7}45%{transform:translate(1px,-2px)}70%{transform:translate(-1px,-4px);opacity:.4}85%{opacity:0}"))
    c.line("fff6ca", 0,0, -1,-3, 1,-6, 0,-8)
    c.line("fff6ca", 4,-1, 5,-3, 4,-5)


def phone(room):
    c = room.cel(182,97)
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
    c.polygon("864639", 101,76, 131,57, 191,79, 159,99, 154,99)
    c.polygon("6f7d93", 102,74, 130,57, 185,78, 185,80, 159,97, 155,97, 103,77, edge=INK)
    c.line("a6b5c4", 158,96, 183,80)
    c.line(INK, 175,86, 178,84)
    c.line(INK, 170,89, 172,88)
    c.polygon("c6d2db", 102,74, 129,56, 184,78, 157,95, 154,95, edge=INK)
    c.line("f8fcf4", 104,74, 155,94, 157,94, 182,78)
    c.line("718296", 124,82, 132,85)
    c.polygon("b5c5d1", 123,80, 131,75, 149,82, 141,87, edge="7f8fa6")
    c.line("ecf0e8", 124,81, 141,88, 149,83)
    c.polygon("232537", 116,68, 130,59, 180,78, 165,87, edge="7f8fa6")
    for row in range(4):
        for col in range(12):
            if row == 0 and 3 <= col <= 7:
                continue
            dx = 4*col + row%2
            x, y = 119+dx+row*3, 68+round(dx*7/18)-row*2
            c.line("536175", x,y, x+2,y+1)
            c.line("9ba9b6", x+2,y, x+3,y-1)
    c.line("74839a", 131,73, 148,80)
    c.line("404458", 132,72, 149,79)
    c.line("202134", 129,57, 183,78, w=2)
    # The lid leans away from the keyboard.
    c.polygon("8295a9", 129,56, 136,21, 138,19, 141,19, 192,39,
              193,41, 186,77, 184,79, edge=INK)
    c.line("f9ffff", 138,20, 140,20, 191,40)
    c.line("c1d2d9", 192,42, 185,76)
    c.polygon("212537", 129,56, 136,22, 138,20, 190,40, 191,42, 184,78, edge=INK)
    c.line("526477", 135,59, 179,76)
    c.line("a9bbcc", 163,31, 164,31)
    room.poses("apps", 7, {0:0, 21:1, 26:2, 38:3, 65:4, 70:0}, laptop_app)


class Display(Cel):
    """Draw a window on the plane of the open lid."""

    def points(self, xy):
        return [(self.x+x-round(y*7/37), self.y+y+round(x*7/18))
                for x,y in zip(xy[::2],xy[1::2],strict=True)]


def fork_model(image):
    c = Cel(image,145,48)
    c.polygon("7fb9cb", -2,4, 30,5, 30,13, 7,12, -2,7)
    c.polygon(STEEL, 0,1, 21,-1, 32,6, 30,11, 8,11, -1,5, edge=INK)
    c.polygon("76879c", 0,1, 21,-1, 31,6, 9,7, edge=INK)
    c.line("cdddeb", 2,2, 20,0)
    c.line("56677c", 10,8, 27,7)
    c.polygon(ORANGE, 20,0, 21,-9, 25,-7, 24,-2, 28,0, 30,-6, 34,-4,
              32,6, 29,8, 22,4, edge=INK)
    c.line(RED, 21,0, 23,3, 29,6, 31,5)
    c.line("fff3a4", 22,-7, 22,-3)
    c.line("ffc858", 31,-4, 32,-3)
    c.polygon(INK, 25,4, 33,11, 30,11, 32,14, 29,15, 28,12, 25,14)
    c.polygon("ffffff", 26,6, 30,10, 28,10, 30,14, 29,13, 28,10, 26,12)


def laptop_app(image, step):
    c = Display(image,138,23)
    c.polygon("bfeaf0", 0,0, 50,0, 50,32, 0,32)
    c.polygon("4a9db1", 0,0, 50,0, 50,3, 0,3)
    for x,color in [(2,"ff6d54"),(5,"ffdc72"),(8,"b9ffd6")]:
        c.line(color, x,1, x+1,1)
    c.line("d5fbfa", 21,1, 29,1)

    if step in (0,1):
        c.polygon("86c9d2", 0,4, 5,4, 5,32, 0,32)
        for y in (6,11,16,21,26):
            c.line("316780", 2,y, 4,y)
        fork_model(image)
        c.line("268497", 44,28, 47,28, 47,25)
    else:
        c.polygon("f1faf5", 0,4, 50,4, 50,32, 0,32)
        c.polygon("38556b", 0,4, 6,4, 6,32, 0,32)
        for y in (7,11,15,19):
            c.line("95cdd7", 2,y, 4,y)
        c.polygon("2b6195", 21,7, 46,7, 46,15, 44,15, 44,18, 40,15, 21,15)
        c.line("c5edff", 24,10, 42,10)
        c.line("c5edff", 24,12, 34,12)
        if step >= 3:
            c.polygon("a5e4d8", 11,18, 36,18, 36,26, 16,26, 12,29, 12,26, 11,26)
            c.line("1d6e6b", 14,21, 33,21)
            c.line("1d6e6b", 14,23, 27,23)
        else:
            for x in (13,16,19):
                c.line("389087", x,22, x+1,22)

    if step in (1,4):
        c.polygon(INK, 9,12, 11,10, 39,10, 41,12, 41,22, 39,24, 11,24, 9,22)
        x = 21 if step == 1 else 11
        c.polygon("dae9f3", x,12, x+8,12, x+8,21, x,21)
        c.polygon(ORANGE, 12,14, 15,13, 18,14, 18,19, 12,19)
        c.polygon("df5126", 15,16, 18,14, 18,18, 15,19)
        c.line("ffedaa", 12,14, 15,16, 18,14)
        c.polygon("20ad92", 22,14, 28,14, 28,18, 25,18, 23,20, 23,18, 22,18)
        c.polygon("55a5f8", 32,14, 38,14, 38,20, 32,20)
        c.line("def1f5", 33,16, 36,16)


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
    c.polygon("9c322d", -28,-51, -25,-59, -8,-66, 7,-60, 1,-16, -19,-20, edge=INK)


def shoes(room):
    c = room.cel(96,104)
    c.polygon("27364f", -4,-15, 25,-14, 36,-9, 37,9, 24,14, 18,1, 2,3, edge=INK)
    c.polygon("334e6b", 25,-10, 33,-9, 35,-6, 35,8, 29,9, 28,-4)
    c.polygon("f27b38", 25,6, 34,6, 41,13, 40,17, 32,18, 25,14, edge=INK)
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


def torso(room, x, y):
    c = room.cel(x,y)
    c.polygon("29374d", -18,11, -13,5, 4,0, 14,7, 18,21, 19,32, 14,37, 4,40, -11,39, -20,33, edge=INK)
    c.polygon("43546a", -15,10, -9,5, 2,3, 12,7, 16,17, 17,24, 14,22, 9,29, 9,14, -2,10)
    c.polygon("1c253c", -15,26, -6,18, 2,24, 12,30, 17,29, 15,35, 8,38, -8,38, -16,32)
    c.line("6d7881", 6,6, 12,10, 14,14)
    c.line(INK, -4,7, 0,11, 5,12, 9,10)
    c.polygon("7a8892", -10,6, -4,5, -1,13, 4,15, 0,8, 9,8, 7,12, 14,9, 1,2)
    c.line(INK, 4,13, 5,20)
    c.rect("d8c4a3", 5,16, 5,17)
    c.polygon(SHADE, -6,-7, 4,-5, 7,6, 3,10, 0,9, -6,5, edge=INK)
    c.line(BLUSH, 2,8, 4,8)
    c.polygon("344860", -19,10, -12,6, -5,8, -1,14, -1,22, -18,25, -22,20, edge=INK)
    c.polygon("5b6c81", -19,11, -12,7, -5,9, -3,14, -7,12, -15,13, -19,18)
    c.line("a6adac", -17,11, -13,9, -9,9)
    c.polygon("1e2b42", -18,21, -10,19, -9,16, -4,20, -13,22)
    c.line("647a8c", -17,23, -3,20)
    c.rect(RED, -15,16, -11,18)
    c.rect("ffa45c", -15,16, -13,16)
    c.rect(IVORY, -12,17, -11,17)


def face(room, x, y):
    c = room.cel(x,y)
    # Cropped hair, receding temples, a day or two of stubble.
    c.polygon(INK,-24,-6,-21,-13,-15,-19,-9,-21,3,-22,12,-20,18,-16,22,-10,
        24,-4,24,4,24,6,24,9,23,11,22,16,18,20,10,23,1,22,-8,20,-14,16,-19,14,-22,8,-24,3)
    c.polygon("d8734e",-21,-6,-17,-15,-10,-19,2,-21,12,-19,17,-15,21,-9,23,-3,23,4,23,7,
        23,9,21,11,20,16,17,19,10,21,0,20,-9,17,-15,13,-20,8)
    c.polygon(SKIN,-17,-6,-14,-15,-7,-19,1,-21,11,-19,17,-15,21,-9,22,-4,21,4,23,7,
        20,10,19,15,15,18,8,20,1,18,-5,16,-9,11,-9,5,-16,4)
    c.polygon(LIGHT,-9,-14,-4,-18,2,-20,10,-18,15,-15,19,-10,21,-5,19,1,17,3,17,10,10,12,
        3,10,0,5,2,2,-4,1,-7,-7)
    c.polygon("ffedbb", -4,-17, 2,-19, 8,-18, 14,-15, 16,-12, 12,-14, 6,-15, 1,-14, -4,-11)
    c.line("fff8d9", 4,-17, 7,-17, 10,-16)
    c.polygon("765247",-23,-7,-20,-12,-15,-17,-8,-20,-3,-20,-9,-16,-11,-11,-11,-7,-8,-5,-5,-7,
        -4,-4,-7,0,-8,8,-11,8,-12,5,-16,4,-17,11,-21,7,-23,3)
    c.polygon("a18773", -22,-7, -20,-12, -15,-17, -8,-20, -3,-20, -8,-17, -13,-13, -14,-8, -10,-3, -5,-6, -8,0, -10,5, -13,1, -20,1)
    c.polygon("c2ac8a", -21,-9, -17,-15, -10,-19, -7,-19, -13,-15, -17,-9, -18,-4, -21,-2)
    c.line("fbe0ad", -18,-12, -14,-16, -9,-18)
    c.line("534040", -21,-1, -18,2, -16,1)
    c.line("d7ba91", -16,-9, -15,-5)
    c.line("d7ba91", -12,-5, -11,-2)
    c.line("5d4644", -10,0, -11,4)
    c.polygon("f7a16b", -17,3, -14,1, -11,2, -9,5, -8,11, -12,13, -16,10, -18,6, edge="76413c")
    c.polygon(LIGHT, -16,4, -14,2, -12,3, -11,5, -14,4, -16,7)
    c.line("bd5645", -15,7, -14,6, -12,7, -12,9)
    c.polygon("d8825b", -8,9, -3,11, 3,12, 8,11, 13,10, 19,12, 20,15, 17,18, 13,20, 7,20, 1,19, -5,16, -8,13)
    c.polygon("ed9e6d", 0,12, 8,11, 14,10, 19,12, 18,16, 13,19, 7,19, 3,17)
    c.line("f9bb85", 7,17, 13,17, 15,16)
    for a,b in [(-7,11),(-5,14),(-2,13),(-1,16),(2,15),(4,18),(7,19),(10,19),
                (14,18),(17,16),(19,13),(6,12),(10,11),(14,11)]:
        c.rect("a95f50", a,b, a,b)
    c.oval("f89467", 0,7, 5,9)
    c.line("f39c71", 18,7, 21,6)
    c.polygon("f2945f", 12,6, 14,4, 16,5, 19,7, 19,9, 16,10, 13,9)
    c.line("ffdd92", 14,6, 17,7)
    c.line("b04a3f", 14,9, 17,9, 18,8)
    c.line("68333a", 5,12, 8,14, 13,14, 16,12)
    c.line("ffcc8c", 8,15, 13,15)
    c.line("643833", 0,-3, 4,-5, 8,-5, 10,-4, w=2)
    c.line("643833", 16,-4, 18,-5, 21,-4, w=2)
    c.line("8f513b", 1,-4, 4,-6, 7,-6)
    c.line("8f513b", 17,-6, 19,-6)
    c.line("783c39", 3,3, 8,3)
    c.line("783c39", 17,3, 20,3)
    c = room.cel(x,y,("eyes",5.7,"0%,51%,55%,93%,97%{opacity:1}52%,94%{opacity:0}"))
    for a,w in [(3,5),(17,4)]:
        c.oval(IVORY, a,0, a+w,6)
        c.oval(INK, a+1,-1, a+w,6)
        c.rect(INK, a+2,0, a+w,4)
        c.line("794639", a+2,4, a+w-1,4)
        c.rect("ffffde", a+2,0, a+2,1)
        c.rect("d38b56", a+2,6, a+w-1,6)


def far_keys(image, lift):
    c = Cel(image,0,0)
    y = 64-lift
    c.polygon(SHADE, 111,75, 118,72, 126,y+5, 133,y, 139,y, 145,y+2,
              147,69, 146,71, 143,71, 142,72, 138,72, 135,71, 130,y+8,
              119,79, 114,80, edge=INK)
    c.polygon(BLUSH, 113,75, 120,72, 127,y+6, 133,y+1, 139,y+1, 144,y+3,
              146,69, 143,70, 138,71, 132,y+6, 129,y+7, 119,78, 115,78)
    c.polygon(SKIN, 115,74, 125,y+6, 134,y+1, 139,y+1, 143,y+3,
              135,y+3, 128,y+7, 117,77)
    c.line(LIGHT, 120,73, 126,y+6, 134,y+1, 139,y+1)
    c.line("934838", 141,y+4, 143,70)
    c.line("934838", 137,y+5, 139,71)


def near_keys(image, lift):
    c = Cel(image,0,0)
    y = 77-lift
    arm = (80,89, 94,87, 100,91, 125,y+3, 133,y+1, 141,y-1,
           148,y-1, 153,y+1, 155,y+4, 154,y+6, 151,y+6, 149,y+7,
           144,y+7, 141,y+6, 133,y+8, 129,y+8, 108,101, 101,104,
           94,104, 88,101, 82,96, 80,93)
    c.polygon(SHADE, *arm)
    c.polygon(BLUSH, 81,90, 93,88, 99,92, 125,y+4, 132,y+3, 142,y,
              148,y, 152,y+2, 154,y+4, 153,y+5, 149,y+6, 142,y+5,
              130,y+7, 107,100, 101,102, 94,102, 87,97, 82,93)
    c.polygon(SKIN, 84,91, 92,89, 98,93, 124,y+5, 134,y+2, 142,y,
              148,y, 152,y+2, 145,y+2, 137,y+5, 127,y+5, 106,97,
              98,100, 92,98, 86,95)
    c.line(LIGHT, 95,94, 99,93, 101,92, 125,y+4)
    c.line(LIGHT, 134,y+2, 142,y, 147,y)
    c.line("d46c4b", 96,90, 98,92, 96,94)
    c.line(SHADE, 150,y+2, 152,y+5)
    c.line(SHADE, 146,y+3, 148,y+6)
    c.line(SHADE, 142,y+4, 144,y+6)
    c.line(INK, *arm, *arm[:2])
    c.polygon(INK, 122,y+4, 128,y+2, 132,y+4, 134,y+8, 126,y+11, 125,y+7)
    c.polygon("466275", 124,y+4, 128,y+3, 131,y+5, 131,y+7, 127,y+8)
    c.polygon("94bbbd", 125,y+4, 128,y+3, 130,y+5, 127,y+6)


def typing(room):
    swivel(room)
    shoes(room)
    c = room.cel(97,65)
    c.polygon("3c5064", 2,4, 8,1, 14,2, 20,5, 21,9, 18,16, 8,21, edge=INK)
    c.line("758698", 12,4, 16,5, 19,8)
    room.poses("keys", 1.6, {0:0, 12:1, 28:0, 48:1, 56:0, 78:1, 88:0}, far_keys)
    torso(room,97,65)
    face(room,96,49)
    c = room.cel(84,118)
    c.polygon("873335",-30,-56,-26,-62,-19,-62,-9,-56,-5,-51,-6,-37,
        -11,-26,-10,-16,-16,-10,-22,-12,-28,-19,-31,-42,edge=INK)
    c.polygon("e43e26",-29,-55,-25,-60,-19,-60,-11,-55,-7,-49,-8,-37,-13,-25,-12,-15,-16,-13,
        -20,-14,-26,-19,-29,-39)
    c.polygon(ORANGE, -27,-56, -24,-60, -19,-60, -11,-55, -7,-50, -8,-41, -11,-44, -13,-51, -19,-54)
    c.line("ffd179", -26,-58, -23,-59, -19,-59, -13,-56)
    c.polygon("aa2825", -29,-50, -24,-48, -20,-39, -20,-23, -14,-17, -17,-14, -24,-18, -27,-26)
    c.polygon("392637", -30,-50, -27,-49, -23,-40, -22,-27, -18,-20, -19,-16, -25,-20, -29,-29)
    c.line("575367", -28,-46, -25,-39, -24,-28)
    c.line("fa7141", -16,-37, -12,-35)
    c.line("fa7141", -17,-34, -13,-32)
    c.line(INK, -13,-16, -1,-23, 7,-18, w=4)
    c.line("4c4e66", -12,-17, -1,-24, 7,-19, w=2)
    c.oval(STEEL, -19,-20, -12,-13, edge=INK)
    c.oval("a38477", -17,-18, -15,-16)
    room.poses("type", 1.6, {0:0, 8:1, 17:0, 35:1, 47:0, 62:1, 75:0, 88:1, 94:0}, near_keys)


def printer(room):
    c = room.cel(239,125)
    c.polygon("a76649", -47,-12, -32,-28, 26,-13, 3,2, -9,4)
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
    c.box(0,-27,38,26,50,"627689","2f3248","242b40")
    c.line("b5c3c3", -37,-95, -13,-107, 24,-89)
    c.line("9da9ad", -37,-94, 0,-76)
    c.polygon("3b4e63", 3,-74, 23,-84, 23,-41, 3,-31, edge=INK)
    c.polygon("1f2c41", 4,-72, 21,-81, 21,-43, 4,-34)
    c.polygon("2c3d53", 5,-71, 19,-79, 5,-50)
    c.polygon("5b7183", 5,-69, 7,-70, 7,-36, 5,-35)
    for j in range(4):
        c.line("59839a", 13,-53+j*2, 19,-56+j*2)
    c.polygon("778591", -34,-91, -3,-76, -3,-30, -34,-46, edge=INK)
    c.polygon("12536a", -33,-88, -5,-74, -5,-36, -33,-50, edge=INK)
    c.polygon("188299", -31,-86, -6,-73, -6,-48, -17,-53, -31,-53)
    c.polygon("224559", -31,-79, -26,-77, -26,-55, -31,-54)
    c.polygon("62bcc1", -30,-86, -27,-85, -27,-55, -30,-54)
    c.polygon(MINT, -12,-76, -8,-74, -8,-49, -12,-50)
    c.polygon("74c1bd", -33,-58, -12,-54, -5,-48, -5,-39, -33,-51)
    c.polygon("e5893c", -33,-56, -22,-61, -5,-53, -5,-44, -12,-41, -33,-52, edge=INK)
    c.polygon("ffd061", -32,-56, -22,-60, -6,-52, -6,-47, -12,-44)
    c.line("ffe875", -32,-54, -12,-44, -6,-47)
    c.line(INK, -20,-50, -12,-53, w=2)
    c.rect(INK, -22,-55, -20,-50)
    c.line("7a8791", -20,-52, -12,-54)
    c.line("defee8", -32,-84, -6,-71, w=2)
    c.line("7adacc", -32,-81, -6,-68)
    c.line("18243c", -33,-78, -6,-65, w=2)
    c.line("4e8b9e", -31,-75, -6,-63)
    c.polygon("498496", -32,-64, -23,-74, -19,-72, -32,-58)
    c.line("58b5c1", -32,-60, -22,-72)
    c.line("84c5c4", -13,-47, -7,-54)
    c.line("9cbdc0", -33,-89, -6,-76)
    c.line("a3bfb9", -30,-46, -16,-39)
    c.line("ecba6b", -25,-42, -17,-38)
    c.line("63ebba", -9,-35, -6,-34, w=2)
    c.line("131e30", -2,-74, -2,-31)
    c.line("769aac", -1,-70, -1,-33)
    c.rect("2c3246", -4,-64, -2,-57, edge=INK)
    c.rect("a5c0c1", -4,-64, -4,-60)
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
    c.oval("f64c25", -6,-111, 11,-87, edge=INK)
    c.oval("ff953d", -5,-110, 9,-89)
    c.oval("d23b23", -3,-108, 8,-90)
    c.oval("9b332c", -1,-105, 7,-92)
    c.oval("252337", -1,-104, 6,-94)
    c.oval("76869a", 0,-102, 4,-95)
    c.oval(INK, 1,-101, 4,-97)
    c.line("ffd474", -4,-105, -3,-107, 1,-110, 4,-110)
    c.line("ff682e", 1,-92, 4,-92, 8,-96)
    c = room.cel(219,56,("extrude",3.4,
        "0%,100%{transform:translate(-4px,-2px)}20%{transform:translate(2px,1px);animation-timing-function:steps(2)}"
        "35%{transform:translate(-2px,-1px)}50%{transform:translate(4px,2px)}"
        "60%{transform:translate(2px,1px)}70%{transform:translate(4px,2px)}80%{transform:translate(-2px,-1px)}"))
    c.polygon("222f44", -5,-7, 4,-3, 4,4, 1,6, -4,3, edge=INK)
    c.line("b3d4c8", -4,-6, 2,-3)
    c.rect("4d5d6a", -3,-3, 1,2)
    c.oval(INK, -3,-2, 1,2)
    c.rect("b4dbd8", -1,-1, 0,0)
    c.line("ff7735", -2,4, 1,5)
    c.rect(INK, -1,5, 0,7)
    c.rect("d5f2dc", -1,7, 0,7)


def rose(room, x, y):
    c = room.cel(x,y)
    c.oval("975e47", -15,-6, 27,4)
    c.oval("b9714b", 10,-15, 39,-2)
    c.oval("704641", -8,-8, 27,1)
    c = room.cel(x,y,("tail",1.8,
        "0%,80%{transform:translateY(0)}10%,40%,60%{transform:translateY(-2px)}"
        "20%,50%,70%{transform:translateY(2px)}30%{transform:translateY(-1px)}"))
    c.polygon("242637", 22,-17, 33,-15, 38,-17, 44,-24, 47,-31, 49,-31, 50,-26, 48,-19, 44,-13, 37,-9, 28,-8, 22,-10, edge=INK)
    c.line("415166", 31,-14, 38,-15, 45,-23, 47,-28, w=2)
    c.line("768897", 39,-16, 44,-22)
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
    # Rose is sitting with her head cocked toward Derek.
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
    c.oval("a6ad34", -7,-13, 6,0, edge=INK)
    c.oval("dcdb39", -6,-12, 4,-2)
    c.line("ffffb1", -6,-10, -3,-9, -2,-6, -3,-4, -5,-3)
    c.line("ffffad", 5,-9, 2,-7, 1,-5, 2,-2)
    c.line("fff68d", -3,-11, 0,-11)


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
    c.box(162,138,84,64,12,"553031","4d2530","38202a")
    c.box(164,134,92,72,6,"83503d","693033","452331")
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
        c.line(rng.choice(("93533b","a46241","6e3d35","8f4b37")),x+s,y+s//2,x+s+w,y+(s+w)//2)
    for i in (17,34,51,68):
        c.line("592f32", 73+i,82-i//2, 162+i,127-i//2)
    c.polygon("613532", 78,80, 140,50, 205,82, 146,112)
    c.oval("5e3533", 173,83, 213,101)


def mat(room):
    c = room.cel(148,116)
    c.box(0,0,72,56,1,"3179a5","235284","0b3351")
    c.line("7bb4cc", -70,-37, -16,-64, 54,-29, 0,-2, -70,-37)
    for i in range(4,70,6):
        c.line("468eb4", -i,-i//2-2, 52-i,-i//2-28)
    for i in range(6,54,6):
        c.line("4989af", i,-i//2-2, i-68,-i//2-36)
    for i in range(2,69,2):
        c.line("a2d2d6",-i,-i//2-2,-i+(3 if i%10==0 else 1),-i//2-(4 if i%10==0 else 3))
    c.line("94cad6", 1,-6, 13,-12, 2,-18, -10,-12, 1,-6)
    c.line("94cad6", -6,-11, 6,-16)
    c.line("94cad6", -5,-10, 5,-15)
    c.line("b2e1df", 1,-9, 8,-12)
    c.polygon("1c567c", -52,-41, -41,-47, -13,-34, -24,-27)
    c.polygon("1c567c", -41,-49, -30,-55, -1,-41, -12,-35)


def tabletop_prints(room):
    for x,y in [(100,81),(113,74)]:
        c = room.cel(x,y)
        c.polygon("294561", -2,1, 6,-3, 30,9, 22,14)
        c.box(21,12,22,8,2,"55576a","282735","222633")
        c.line("a9a09e", 0,-2, 21,8)
        c.polygon("242335", 20,11, 20,3, 23,2, 23,7, 26,6, 26,1, 29,0, 29,8, edge="101829")
        c.line("747586", 20,3, 22,2)
        c.line("929496", 26,1, 28,0)
        c.line("858ba3", 21,4, 21,9)
        c.line("aba7a4", 2,-2, 21,7)
        c.line("bec8c1", 27,1, 28,0)
        c.line("60657a", 27,2, 27,6)
        if x==90:
            c.line("9d948d", 23,4, 24,6, 25,3)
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
    room.poses("show", 5.6, {
        0:0, 10:1, 14:2, 18:3, 23:4, 44:3, 66:4, 72:3, 75:2, 78:1, 85:0,
    }, raised_arm)
    face(room,82,32)
    c = room.cel(82,32,("talk",3.2,
        "0%,7%,19%,31%,45%,64%,70%,90%,100%{opacity:0}"
        "4%,14%,26%,36%,60%,68%,72%,79%{opacity:1}"))
    c.polygon("723535", 5,12, 9,13, 14,13, 16,12, 14,16, 11,17, 8,16)
    c.line(IVORY, 8,13, 13,13)
    c.line("f87256", 10,16, 13,16)
    pointing_hand(room)


def pointing_hand(room):
    c = room.cel()
    c.polygon(SHADE, 65,73, 78,71, 81,77, 92,74, 95,73, 100,73,
              106,74, 108,76, 107,78, 100,78, 101,81, 99,83,
              95,83, 92,82, 84,86, 78,89, 72,89, 68,87, 65,82, edge=INK)
    c.polygon(BLUSH, 66,74, 77,72, 81,78, 91,75, 96,74, 104,75,
              106,77, 98,77, 100,80, 98,82, 93,81, 84,84, 76,88,
              71,87, 68,84, 66,79)
    c.polygon(SKIN, 68,75, 76,73, 79,79, 92,75, 96,74, 104,75,
              106,76, 99,77, 96,81, 93,80, 83,83, 74,86, 70,84, 68,81)
    c.line(LIGHT, 77,80, 82,78, 92,75, 96,74, 100,74)
    c.line("d46c4b", 79,77, 80,79, 78,80)
    c.line(SHADE, 96,79, 98,78, 100,78)
    c.line(SHADE, 97,81, 100,81)
    c.polygon(INK, 82,77, 87,75, 91,77, 93,82, 87,85, 86,81)
    c.polygon("466275", 84,77, 87,76, 90,78, 90,80, 87,81)
    c.polygon("94bbbd", 85,77, 87,76, 89,78, 87,79)


def raised_arm(image, lift):
    # The wrist swings toward the shoulder as the print rises. The elbow lifts a pixel.
    x, y = (125,124,123,121,119)[lift], 60-lift
    e = 61 - lift//3
    c = Cel(image,0,0)
    c.polygon(SHADE, 99,62, 105,56, 112,e-5, x-3,y-17, x+7,y-17,
              x+6,y-11, 123,e, 121,e+4, 117,e+6, 112,e+6, 102,65, edge=INK)
    c.polygon(BLUSH, 101,62, 106,57, 113,e-4, x-2,y-16, x+6,y-16,
              x+4,y-10, 121,e, 119,e+3, 115,e+5, 110,e+4, 103,64)
    c.polygon(SKIN, 102,61, 106,58, 113,e-4, x-2,y-15, x+3,y-13,
              118,e, 115,e+3, 111,e+2, 104,63)
    c.line(LIGHT, 104,60, 107,58, 111,e-3)
    c.line(LIGHT, 114,e-4, x-2,y-15)
    c.line("d46c4b", 111,e-4, 112,e-3, 111,e-1)

    c = Cel(image,x,y)
    # The print is held upside down, open end toward the tube.
    c.polygon("151825", 0,-26, 28,-33, 41,-30, 43,-27, 12,-17, -1,-22, edge="161622")
    c.polygon("53566a", 0,-26, 27,-34, 41,-30, 11,-21, edge=INK)
    c.line("999798", 2,-26, 27,-32, 38,-30)
    c.line("747985", 14,-22, 38,-29)
    c.polygon("292835", 25,-25, 43,-30, 43,-12, 37,-10, 36,-21, 33,-20, 32,-8, 26,-6, edge="171928")
    c.polygon("464858", 27,-24, 41,-28, 41,-25, 35,-24, 31,-22, 29,-11, 27,-9)
    c.line("adb4b1", 26,-24, 40,-28)
    c.line("8d939f", 39,-24, 39,-16)
    c.line("626175", 27,-21, 27,-11)
    c.line("6f7285", 38,-23, 38,-13)
    c.line("151322", 32,-12, 34,-21, 36,-21)
    grip = (-3,-15, -4,-17, -5,-21, -5,-26, -4,-29, 0,-33, 5,-33, 11,-30,
            10,-27, 7,-26, 4,-28, 2,-23, 12,-24, 14,-22, 13,-19, 11,-18,
            12,-15, 9,-12, 6,-12)
    c.polygon(SKIN, *grip)
    c.line(INK, *grip)
    c.line(BLUSH, -1,-14, 1,-12, 5,-12)
    c.line(LIGHT, -4,-24, -3,-29, 1,-32, 5,-32, 9,-30)
    c.line(SHADE, -1,-22, 3,-21, 11,-23)
    c.line(SHADE, -2,-18, 5,-17, 12,-19)
    c.line(SHADE, 0,-14, 6,-14, 9,-15)
    c.line(LIGHT, 0,-20, 5,-19, 11,-21)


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
    c.polygon("485269", 17,-38, 22,-42, 26,-42, 27,-35, 17,-37)
    c.oval(SKIN, 19,-47, 26,-40, edge="955648")
    c.rect(INK, 23,-44, 23,-43)
    c.rect(INK, 25,-44, 25,-43)
    c.line(BLUSH, 26,-40, 30,-41, w=2)
    c.line(INK, 28,-41, 35,-40, 35,-36, w=2)
    c.line(INK, 32,-40, 32,-37, w=2)
    c.line("ccd3ae", 15,-51, 39,-45)
    c = room.cel(212,91,("record",2.6,"0%,100%{opacity:1}55%{opacity:.45}"))
    c.oval("ff482e", -17,-48, -14,-45)
    c.line("ffac35", -16,-47, -15,-47)
    c.rect("ff3622", 18,-47, 19,-46)


def nap(room):
    c = room.cel(90,128)
    c.oval("aa6849", -31,-18, 36,10)
    c.oval("774646", -23,-8, 28,9)
    c.polygon("202436",-30,-11,-27,-20,-19,-25,-10,-25,2,-20,13,-19,
        22,-12,21,0,10,6,-8,4,-22,0,-29,-6,edge="131425")
    c.polygon("363c50", -29,-11, -26,-19, -20,-23, -11,-24, 4,-19, 11,-18, 15,-13, 0,-11, -19,-7)
    c.polygon("505e6b", -26,-18, -19,-23, -12,-23, 2,-18, -12,-19, -21,-14)
    c.line("7a8891", -22,-21, -17,-23, -12,-23)
    c.polygon("2a2b3e", -11,-10, -2,-12, 8,-9, 4,-7, -10,-4)
    c.polygon("181b2f", -27,-8, -17,-14, -4,-11, 4,-6, 1,-2, -11,-2, -19,-2)
    c.line("424a5d", -23,-11, -18,-13, -12,-13, -6,-10)
    c.polygon("262c3d",-27,-16,-26,-9,-18,-4,2,1,13,0,13,3,5,6,-10,6,-20,3,-29,-3,-32,-9,
        -32,-14,-28,-19,edge="1a1d2e")
    c.line("505a6b", -29,-16, -30,-12, -27,-6, -21,-2, -6,3, 1,3)
    c.polygon("2f3548", 5,-6, 23,-3, 29,3, 29,6, 24,8, 16,5, 6,7, 4,4, edge="17192a")
    c.line("5e6874", 16,3, 24,4, 27,6)
    c.line("111322", 23,7, 22,5)
    c.line("111322", 26,7, 25,5)
    c = room.cel(90,128,("dream",4.6,
        "0%,100%{transform:translateY(0)}32%{transform:translateY(-1px)}"
        "52%{transform:translateY(-2px)}62%{transform:translateY(-1px)}77%{transform:translateY(0)}"))
    c.polygon("9e2730", -2,-14, 4,-20, 13,-21, 18,-18, 4,-6, -1,-8, edge="252435")
    c.line(RED, -1,-11, 2,-18, 10,-20, w=2)
    c.line(ORANGE, 0,-12, 2,-17, 5,-18)
    c.polygon("1f2538",3,-19,9,-24,20,-25,29,-21,32,-14,31,-9,34,-6,33,-2,26,1,
        16,0,10,-2,3,-9,edge="121725")
    c.polygon("384255", 5,-18, 11,-23, 20,-24, 28,-20, 30,-15, 24,-17, 20,-14, 15,-14, 12,-10, 5,-12)
    c.polygon("636e7a", 10,-21, 17,-23, 23,-22, 27,-19, 20,-20, 15,-18)
    c.line("8d9aa1", 13,-22, 17,-23, 20,-23)
    c.polygon("171a2c", 10,-21, 15,-19, 16,-12, 10,-4, 5,-3, 0,-8, 1,-16, edge="101421")
    c.polygon("30374b", 12,-20, 15,-16, 13,-10, 8,-6, 3,-8, 2,-15)
    c.polygon("50586d", 11,-20, 13,-17, 7,-14, 4,-10, 3,-15)
    c.line("5d6d80", 17,-12, 19,-14, 22,-14)
    c.line("78818a", 27,-15, 29,-15)
    c.line("101220", 17,-10, 19,-8, 22,-8, 23,-9, w=2)
    c.line("0e1320", 27,-11, 28,-10, 30,-10)
    c.polygon("3e4659", 18,-5, 22,-7, 26,-9, 32,-8, 36,-4, 34,0, 28,1, 21,0, edge="181a29")
    c.line("607082", 24,-7, 27,-8, 32,-7)
    c.oval("0c1220", 28,-7, 36,-2)
    c.line("839198", 31,-6, 34,-6)
    c.rect("111523", 25,-4, 25,-4)
    c.rect("111523", 23,-3, 23,-3)


def build():
    room = Room("desk")
    floor(room)
    case(room)
    planter(room,31,110)
    printer(room)
    desk(room)
    typing(room)
    rose(room,170,153)
    ball(room,145,156)
    room.write()
    room.share()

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
