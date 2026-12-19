"""Countertop objects shared by the color and scene comparisons."""
from ink import *

ORANGE = ("#913723", "#d14a21", "#ff8a2d", "#ffca73")
BERRY = ("#501f49", "#7a2453", "#c03670", "#ff95ac")
CREAM = "#fff1ce"
EDGE = "#382a38"


def oval(x, y, rx, ry, color):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{color}"/>'


def place(shape, x, y, scale=1):
    return group(shape, f"translate({x} {y}) scale({scale})")


def cap():
    out = rect(-16, 1, 32, 19, "#eab66b", 4, EDGE, 3)
    out += rect(-14, 3, 25, 12, CREAM, 2)
    for x in range(-10, 14, 5):
        out += line(x, 8, x, 14, "#c98c57", 2)
    return out


def bottle(colors, opened=False):
    dark, mid, bright, light = colors
    out = path("M-12 10H12V35C12 49 33 49 33 72V139Q33 150 22 150H-22"
               "Q-33 150 -33 139V72C-33 49 -12 49 -12 35Z", mid, EDGE, 4)
    out += path("M-12 17H12V35C12 49 31 49 31 72V139Q31 148 22 148H-22"
                "Q-31 148 -31 139V132H13Q19 132 19 121V70C19 49 5 51 5 35V26H-12Z", dark)
    out += path("M-31 74Q0 80 31 74V121Q0 127 -31 121Z", bright)
    out += path("M19 76L31 74V121L19 123Z", mid)
    out += path("M-22 65Q-21 59 -13 54M-23 81V113M-23 132V138", stroke=light, sw=5)
    out += circle(0, 100, 14, "none", CREAM, 6)
    if opened:
        return (out + rect(-15, 9, 30, 10, mid, 4, EDGE, 3)
                + oval(0, 10, 14, 4, light) + oval(0, 10, 10, 2.5, EDGE))
    return out + cap()


def drink(colors):
    dark, mid, bright, light = colors
    out = path("M-33 0H33L26 96Q25 103 0 103Q-25 103 -26 96Z", "#e8fcf1", EDGE, 4)
    out += path("M-29 17H29L22 94Q0 100 -22 94Z", bright)
    out += path("M12 17H29L22 94Q0 100 -22 94L-22 88H6Z", mid)
    out += oval(0, 17, 29, 5, light)
    for x, y, angle in [(-16, 15, -20), (3, 18, 16), (11, 8, -8)]:
        out += group(rect(x-7, y-7, 14, 14, "#fff9e5", 3, light, 2), f"rotate({angle} {x} {y})")
    out += path("M-20 29L-17 73", stroke=CREAM, sw=4)
    for x, y, r in [(-6, 37, 3), (5, 51, 2), (0, 73, 4), (14, 34, 3), (-8, 60, 2)]:
        out += circle(x, y, r, light)
    out += circle(29, 0, 19, "#d9df52", "#467236", 4)
    for angle in range(0, 360, 60):
        out += group(line(29, 0, 29, 15, "#fffcc8", 2), f"rotate({angle} 29 0)")
    return out + line(29, 0, 29, 20, EDGE, 3)
