from ink import *


def puffin():
    black, orange = "#18293a", "#ef5425"
    out = path("M-7-12L-9 1H-25Q-21-5-15-5L-15-14M17-11L20 1H2Q6-5 12-5L10-12", orange)
    out += path("M-34-54Q-38-84-13-96C7-105 30-97 30-75L27-64Q54-44 60-21L78-7L46-12Q25-1 4-8Q-28-15-34-54Z", black)
    out += path("M-29-59Q-5-56 9-67Q6-34 33-16C7-2-23-17-29-59", PAPER)
    out += path("M-32-72C-27-100 17-96 19-73Q17-60-7-63L-29-66Z", "#ecebe7")
    out += path("M-30-77Q-52-71-57-48Q-28-53-13-63L-23-69Z", orange)
    out += path("M-32-77L-14-64L-32-56Q-28-68-32-77", "#465a69", GOLD, 3)
    out += circle(-13, -65, 5, GOLD) + circle(-9, -79, 5, black) + circle(-10, -80, 1.6, "white")
    return out + path("M22-54Q42-46 47-28L31-34 43-24Q20-32 22-54", "#394658")


def ledge(earlier):
    out = rect(0, 0, 320, 166, "#a7e0eb") + circle(103, 53, 23, "#fff4ba")
    out += path("M0 81V57L20 54 52 65 56 75 83 77 84 87H0Z M251 88L269 66 320 46V88Z", "#629da2")
    out += rect(0, 81, 320, 85, "#20859a")
    out += path("M87 86h33m-26 5h14m-28 8h38M31 114h21m-39 15h12M274 96h24", stroke="#baeae5", sw=3)
    out += path("M56 166L84 128 155 119 193 125 247 119 320 119V166Z", "#3a4852")
    out += path("M77 139L87 126 131 121 157 103 203 121 270 111 320 104V129L274 127 220 139 168 130 116 139Z", "#97b54e")
    out += path("M103 166L127 145 163 139 182 166M219 166L249 139 290 133 300 166", "#69777c")
    out += path("M268 119l-7-17 11 9 2-19 4 17 14-13-7 19", "#829e39")
    if earlier:
        out += group(puffin(), "translate(195 125)")
    out += rect(12, 12, 65, 31, "#162533", 5)
    return out + text(44, 34, "8:15" if earlier else "8:20", 20, "white", 700, "middle", MONO)


def draw(side, changed):
    if side:
        out = bg("#f2f7f4") + ledge(earlier=True)
        if changed:
            out += text(17, 210, "Update failed", 22, RUST, 700)
            out += rect(211, 182, 92, 42, TEAL, 9)
            return out + text(257, 210, "Retry", 20, "white", 700, "middle")
        out += text(17, 196, "Updating…", 21, INK, 700) + text(303, 196, "60%", 20, TEAL, 700, "end")
        return out + rect(17, 208, 286, 13, "#c5dcd6", 7) + rect(17, 208, 172, 13, TEAL, 7)

    out = bg("#162533")
    out += rect(20, 24, 26, 20, PAPER, 4) + path("M49 29L59 23V45L49 39Z", PAPER)
    out += text(74, 42, "Cliff cam", 24, PAPER, 700)
    if changed:
        return out + group(ledge(earlier=False), "translate(0 64)")
    out += circle(160, 125, 34, "none", "#405566", 10)
    out += path("M160 91A34 34 0 0 1 184 149", stroke="#75e3d7", sw=10)
    return out + text(160, 202, "Loading…", 22, PAPER, 400, "middle")
