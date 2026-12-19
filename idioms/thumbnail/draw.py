from ink import *

BLACK = "#142a36"
CREAM = "#fff8da"


def toucan():
    body = path("M5 168Q9 133 19 108C25 93 16 72 35 56Q49 44 73 56L76 91"
                "Q87 112 81 137L96 168Z", BLACK)
    body += path("M12 168Q22 106 45 116Q64 122 34 168Z", "#24495a")
    body += path("M70 60C39 46 25 82 47 98Q67 113 67 138Q87 120 76 90Z", CREAM)
    body += path("M66 55C105 50 142 62 132 105Q124 94 112 94L71 94Q76 74 66 55Z", "#fd7827")
    body += path("M73 82L119 80L125 96L71 94Z", "#cf4021")
    body += path("M117 64Q139 74 132 105Q124 94 110 94Q124 82 117 64Z", BLACK)
    body += path("M66 55Q79 76 71 94", stroke=BLACK, sw=5)
    return body + circle(52, 74, 11, "#55babe") + eye(52, 74)


def eye(x, y):
    return circle(x, y, 6.5, BLACK) + circle(x + 2, y - 2, 2, CREAM)


def flamingo():
    pink = "#ee5772"
    body = path("M41 168C38 131 94 120 93 94Q92 77 73 83Q51 92 43 75"
                "C30 38 110 34 118 86C124 126 77 131 76 168Z", pink)
    body += path("M70 168C67 135 120 121 112 80C130 126 87 132 90 168Z", "#c82f55")
    body += path("M46 59L24 72Q10 80 18 97L35 124Q31 93 60 83Z", CREAM)
    body += path("M16 83L41 94Q32 104 35 124Q11 104 16 83Z", BLACK)
    body += path("M25 91Q25 81 50 75", stroke=BLACK, sw=2)
    return body + circle(60, 66, 10, "#ffdb80") + eye(60, 66)


def leaves():
    return path("M140 91Q116 106 116 136Q109 111 90 105Q92 130 110 147"
                "Q93 133 68 137Q75 151 96 159Q73 156 61 168H140Z", "#10645b") + path(
                "M0 126Q22 134 29 157Q35 136 57 126Q55 154 33 164Q56 153 75 168H0Z", "#289985")


def poster(changed):
    out = rect(0, 0, 140, 168, "#ffd56d") + text(70, 38, "BIRDS", 34, BLACK, 900, "middle")
    return out + (flamingo() if changed else toucan()) + leaves()


def ferns():
    out = rect(0, 0, 140, 168, "#105349") + text(70, 38, "FERNS", 32, CREAM, 900, "middle")
    out += path("M30 168L100 67", stroke="#b7dd8c", sw=4)
    out += path("M96 73Q89 50 116 46Q117 66 96 73Z", "#b7dd8c")
    for i in range(4):
        pair = path("M0 0Q3-26 42-44Q43-13 0 0ZM0 0Q-3-26-42-44Q-43-13 0 0Z", "#b7dd8c")
        out += group(pair, f"translate({89-14*i} {84+20*i}) rotate(34) scale({.5+.2*i})")
    return out


def draw(side, changed):
    if side:
        out = bg("#f6f9f4") + text(16, 32, "Recent files", 24, INK, 700)
        for y, name, when, art in ((43, "Birds.pdf", "Just now", poster(changed)),
                                   (141, "Ferns.pdf", "Monday", ferns())):
            out += line(16, y, 304, y, "#cbd9ce", 1)
            out += group(art, f"translate(16 {y + 7}) scale(.5)")
            out += text(104, y + 45, name, 23, INK, 700) + text(104, y + 69, when, 17, MUTED)
        return out
    out = bg("#405261") + rect(0, 0, 320, 44, "#f2f2ef")
    out += path("M82 6H98L108 16V38H82Z", "#b43131") + path("M98 6V16H108Z", "#ffb2a3")
    out += text(95, 31, "PDF", 11, PAPER, 700, "middle") + text(119, 30, "Birds.pdf", 22, INK, 700)
    out += rect(94, 62, 140, 168, "#253847") + group(poster(changed), "translate(90 58)")
    out += rect(13, 58, 44, 168, "#23333f", 6) + rect(17, 62, 36, 36, "#5b7488", 4)
    out += path("M27 67L48 81L38 82L43 91L38 94L33 84L27 91Z", PAPER)
    out += text(35, 129, "T", 28, PAPER, 700, "middle", SERIF)
    out += rect(25, 145, 20, 20, "none", 1, PAPER, 3)
    return out + circle(35, 198, 11, "none", PAPER, 3)
