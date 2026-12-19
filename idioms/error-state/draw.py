from ink import *


def dahlia():
    out = rect(-50, -50, 100, 100, "#15585b")
    out += path("M-50-35Q-17-39 0-8Q-30-3-50-35 M50-49Q48-15 20-5Q15-33 50-49 M14 50L0 17Q31 25 44 50Z", "#47956f")
    petal = "M0 1C-13-12-8-39 0-44C10-34 11-14 0 1Z"
    for scale, fill in [(1, "#d34131"), (.81, "#ff7654"), (.58, "#ffc072"), (.35, "#ef623b")]:
        ring = "".join(group(path(petal, fill), f"rotate({angle})") for angle in range(0, 360, 30))
        out += group(ring, f"rotate({scale * 80}) scale({scale})")
    return out + circle(0, 0, 7, GOLD)


def backup(changed):
    out = bg("#f3f6f5")
    out += path("M25 43A9 9 0 0 1 23 25A12 12 0 0 1 46 28A8 8 0 0 1 46 43Z", TEAL)
    out += text(66, 43, "Photo backup", 24, INK, 700)
    out += group(dahlia(), "translate(65 115) scale(.94)")
    out += text(128, 91, "Dahlia.heic", 22, INK, 700)
    color = TEAL if changed else RUST
    out += circle(140, 119, 12, color)
    if changed:
        out += path("M134 119l4 4 8-9", stroke="white", sw=3)
    else:
        out += line(140, 113, 140, 119, "white", 3) + circle(140, 125, 1.7, "white")
    out += text(160, 125, "Backed up" if changed else "Upload failed", 19, color, 700)
    out += text(128, 155, "Just now" if changed else "Connection lost", 18, MUTED)
    out += rect(18, 180, 284, 44, TEAL, 9)
    return out + text(160, 209, "View photo" if changed else "Try again", 21, "white", 700, "middle")


def kiosk(changed):
    dark = "#24263f"
    out = bg(dark)
    if changed:
        out += rect(104, 12, 112, 112, "white")
        out += group(dahlia(), "translate(160 68)")
    else:
        out += path("M121 119V18H173L199 44V119Z M173 18V44H199", "none", PAPER, 4)
        out += text(160, 83, "HEIC", 23, PAPER, 700, "middle")
        out += circle(199, 111, 19, "#ff8777", dark, 4)
        out += path("M193 105l12 12m0-12-12 12", stroke=dark, sw=4)
    out += text(160, 160, "Dahlia.jpg" if changed else "Can’t open HEIC", 23, PAPER, 700, "middle")
    out += rect(31, 180, 258, 44, GOLD, 22)
    return out + text(160, 209, "Print photo" if changed else "Choose a JPEG", 21, dark, 700, "middle")


def draw(side, changed):
    return kiosk(changed) if side else backup(changed)
