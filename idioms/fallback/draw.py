from ink import *

NAVY = "#16283d"
MINT = "#6ae3cd"
RED = "#c43f32"


def source_icon(is_map, available):
    if is_map:
        glyph = path("M-15 -11L-5 -15 5 -11 15 -15V11L5 15 -5 11 -15 15ZM-5 -15V11M5 -11V15", stroke=PAPER, sw=2.7)
    else:
        glyph = rect(-16, -10, 22, 20, PAPER, 4) + path("M9 -5L17 -10V10L9 5Z", PAPER)
    if not available:
        glyph += line(-15, -15, 15, 15, RED, 8) + line(-15, -15, 15, 15, PAPER, 4)
    return circle(0, 0, 24, TEAL if available else RED) + glyph


def call(video):
    out = bg("#28354e")
    if video:
        hair, skin = "#462732", "#b26743"
        out += rect(0, 0, 320, 172, "#ffcb8a")
        out += path("M77 172Q54 9 157 8Q261 4 243 172Z", hair)
        out += path("M43 172C52 125 267 125 277 172Z", "#17817a")
        out += rect(143, 108, 34, 47, skin, 16) + circle(160, 80, 52, skin)
        out += path("M104 79Q99 21 161 21Q218 22 215 71Q172 64 159 42Q139 70 104 79", hair)
        for x in (140, 180):
            out += circle(x, 82, 4, hair)
            out += path(f"M{x-9} 72q9 -6 18 -1", stroke=hair, sw=3)
        out += path("M144 102Q162 108 176 101Q161 128 144 102Z", PAPER)
    else:
        heights = (3, 5, 9, 21, 13, 5, 10, 22, 35, 54, 42, 24, 14, 8, 21, 34, 28, 16, 7, 4, 13, 22, 11, 5, 3)
        for i, h in enumerate(heights):
            x = 28 + i * 11
            out += line(x, 86 - h, x, 86 + h, MINT, 6)
    out += rect(0, 172, 320, 68, NAVY)
    out += circle(78, 206, 24, TEAL)
    out += rect(72, 191, 12, 19, PAPER, 6)
    out += path("M67 203V205A11 11 0 0 0 89 205V203M78 216V221M73 221H83", stroke=PAPER, sw=3)
    out += circle(160, 206, 24, RED)
    out += path("M143 208C144 193 176 193 177 208L176 211 168 209 167 204Q160 201 153 204L152 209 144 211Z", PAPER)
    return out + group(source_icon(False, video), "translate(242 206)")


def navigation(mapped):
    if mapped:
        out = bg("#dce6d7")
        out += path("M21 0Q31 47 0 87V240H38Q91 145 62 102T68 0Z", "#80bdce")
        out += path("M60 61H320M48 129H320M49 201H320M117 0V240M199 0V240M275 0V240",
                    stroke="white", sw=16)
        out += path("M199 193V61H85", stroke=TEAL, sw=12)
    else:
        out = bg(NAVY)
        out += path("M199 193V78Q199 61 182 61H122M148 34L121 61 148 88", stroke=MINT, sw=21)
    out += path("M199 165L178 211 199 201 220 211Z", "#216cbd", "white", 4)
    out += circle(85, 61, 7, RED, PAPER, 3)
    out += line(85, 57, 85, 13, INK if mapped else PAPER, 4) + path("M87 13H60L68 24 60 35H87Z", RED)
    return out + group(source_icon(True, mapped), "translate(277 199)")


def draw(side, changed):
    return navigation(changed) if side else call(changed)


def thumbnail():
    return (pair(call(True), call(False)),
            "The camera switches off. A voice waveform replaces the caller’s picture and the microphone stays on.")
