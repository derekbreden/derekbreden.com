"""Art and small controls shared by the window examples."""

from ink import *


def label(x, y, caption, size=16, fill=INK, weight=700, font=SANS):
    return text(x, y, caption, size, fill, weight, "middle", font)


def frame(x, y, width, height, fill=PAPER, radius=10):
    shadow = rect(x+1, y+5, width, height, INK, radius)
    return f'<g opacity=".17">{shadow}</g>' + rect(x, y, width, height, fill, radius)


def cursor(x, y):
    pointer = path("M0 0L3 23l6-6 6 10 5-3-6-10 9-2Z", "#14232d", "white", 1.7)
    return group(pointer, f"translate({x} {y})")


def poppies():
    picture = rect(0, 0, 268, 144, "#72b6c0")
    picture += circle(208, 42, 32, "#ffe7a4")
    picture += path("M0 68Q31 47 76 64T176 69Q228 50 268 62V144H0", "#387971")
    picture += path("M0 95Q83 64 143 92T268 84V144H0", "#1e524c")
    picture += path("M0 115Q30 89 86 110T202 115Q245 104 268 119V144H0", "#133e40")
    for x, y in [(12,80), (233,85), (217,80), (190,87), (85,88), (98,92), (30,71)]:
        picture += circle(x, y, 3, "#ffd172")
    for x, y, size, angle in [(44,81,.67,-12), (178,67,.74,18), (108,40,1,-7), (231,111,.56,7)]:
        stem = f"M{x} {y}q16 33 7 {142-y}M{x+12} {y+32}l-20-13"
        picture += path(stem, stroke="#accb77", sw=3)
        bloom = path("M1 12Q-17 22-28 5T-30-20Q-17-29-6-17Q1-34 22-23T18 0Z", "#d84529")
        bloom += path("M-2-3Q13-15 29-13T33 6Q26 23 6 17Q-19 23-29 2Q-23-13-2-3", "#ff6d3b")
        bloom += path("M-22-4Q-15 9 0 6T30-10Q27 5 10 11T-22-4", "#ff9e45")
        bloom += circle(0,-4,8,"#5e2930") + circle(1,-6,3,"#f8c74f")
        picture += group(bloom, f"translate({x} {y}) rotate({angle}) scale({size})")
    return picture
