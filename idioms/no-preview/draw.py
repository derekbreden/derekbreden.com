from ink import *


def cat():
    out = rect(-67, -73, 134, 146, "#8bc9c5", 9)
    out += circle(31, -40, 22, "#ffeba7")
    out += path("M-67 33Q-39 11-17 19T29 21L67 0V64Q67 73 58 73H-58Q-67 73-67 64Z", "#3b9294")
    out += path("M-39 73Q-32 26-8 25H8Q32 26 39 73Z", "#dc6c30")
    out += path("M-21 41L0 67 21 41Z", PAPER)
    out += path("M-46-6L-43-55-17-32Q0-39 17-32L43-55 46-6C58 22 29 43 0 43S-58 22-46-6", "#f79b45")
    out += path("M-39-22L-38-43-25-30Z M39-22L38-43 25-30Z", "#a8442b")
    out += path("M-15-33L-11-18-6-35 0-14 6-35 11-18 15-33Q0-38-15-33Z", "#c55b29")
    out += path("M-31 16Q-29 0-6 6L0 11 6 6Q29 0 31 16C30 44-30 44-31 16Z", PAPER)
    for sign in (-1, 1):
        out += circle(sign*21, -4, 5, INK) + circle(sign*21-1, -6, 1.7, PAPER)
        out += line(sign*18, 14, sign*56, 9, INK, 2)
        out += line(sign*18, 19, sign*55, 25, INK, 2)
    out += path("M-6 10L0 15 6 10Z", INK, INK, 2)
    return out + path("M-10 20Q-6 25 0 16Q6 25 10 20", stroke=INK, sw=2)


def photo_slot():
    out = '<rect x="-67" y="-73" width="134" height="146" rx="9" fill="#e7e8df" stroke="#87948e" stroke-width="3" stroke-dasharray="8 6"/>'
    out += path("M-39-7L-37-44-13-28Q0-32 13-28L37-44 39-7C48 25 20 33 0 33S-48 25-39-7", "#a7b8ae")
    return out + path("M-35 73Q-31 25 0 25T35 73Z", "#a7b8ae")


def camera():
    out = circle(0, 0, 39, TEAL, PAPER, 5)
    out += path("M-22-12H-12L-8-19H8L12-12H22V16H-22Z", PAPER, PAPER, 3)
    out += circle(0, 1, 11, TEAL) + circle(0, 1, 7, PAPER)
    out += circle(26, -24, 14, GOLD, TEAL, 3)
    return out + line(20, -24, 32, -24, INK, 4) + line(26, -30, 26, -18, INK, 4)


def lock(opened):
    out = circle(0, 0, 39, "#263d50", "#a8ded9", 4)
    out += path("M-12-5V-15A12 12 0 0 1 12-15V-5" if not opened else
                "M-12-5V-15A12 12 0 0 1 10-23", stroke=PAPER, sw=6)
    out += rect(-20, -7, 40, 31, GOLD if not opened else "#88debe", 5)
    return out + circle(0, 6, 5, INK) + line(0, 6, 0, 15, INK, 4)


def draw(side, changed):
    out = bg("#1a3144" if side else "#e9ddc7")
    if side:
        for rotation in (-12, 9):
            out += group(rect(-76, -82, 152, 164, "#617a87", 10, "#293e51", 2),
                         f"translate(151 115) rotate({rotation})")
        out += rect(74, 33, 154, 166, "#e3e5db", 12)
        photo = cat() if changed else rect(-67, -73, 134, 146, "#415867", 9)
        out += group(photo, "translate(151 116)")
        return out + group(lock(changed), "translate(220 171)" if changed else "translate(151 116)")
    out += rect(55, 18, 190, 204, PAPER, 14)
    out += group(cat() if changed else photo_slot(), "translate(150 120)")
    if not changed:
        out += group(camera(), "translate(221 171)")
    return out
