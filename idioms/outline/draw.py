from ink import PAPER, bg, circle, group, line, path, rect


def eggs(outline):
    out = bg('#e39a73')
    for i in range(13):
        out += rect(0, 20*i, 320, 9, '#eda782')
    for i in range(16):
        out += rect(20*i, 0, 9, 240, '#ffe0b33b')
    out += circle(160, 125, 109, '#bd755e') + circle(160, 120, 109, '#f6ecde')
    out += circle(160, 120, 96, '#fffaf0', '#dcc4a8', 3)
    out += path('M23 56V85Q31 96 39 85V56M31 56V184', stroke='#fff6d8', sw=6)
    out += path('M285 56Q306 73 297 132H285Z', '#fff6d8') + line(288, 65, 288, 184, '#fff6d8', 7)
    edge = '#6d3833' if outline else 'none'
    for x, y, rotation in ((145, 78, -17), (123, 140, -80), (197, 139, 125)):
        egg = path('M-52 -5C-64 -47 -2 -54 29 -41S66 2 49 26S6 36 -20 42Q-60 50 -52 -5Z', PAPER, edge, 4.5)
        egg += circle(3, 0, 23, '#ffb62d', edge, 4)
        egg += path('M-10 -6Q-8 -12 0 -14', stroke='#fff39e', sw=5)
        out += group(egg, f'translate({x} {y}) rotate({rotation}) scale(.94)')
    return out


def cards(outline):
    out = bg('#115451')
    for y in range(0, 260, 30):
        for x in range(0, 340, 30):
            out += path(f'M{x} {y-4}l4 4l-4 4l-4 -4Z', '#216360')
    suits = [
        path('M0 29C-65 -17 -17 -42 0 -18C17 -42 65 -17 0 29Z', '#db4139'),
        path('M0 -30C72 31 5 26 4 10L10 29H-10L-4 10C-5 26 -72 31 0 -30Z', '#243048'),
        path('M0 -30L24 0L0 30L-24 0Z', '#db4139')
    ]
    for (x, y, angle), suit in zip(((83, 126, -16), (160, 108, 0), (237, 126, 16)), suits):
        card = rect(-54, -78, 108, 156, PAPER, 10, '#111d37' if outline else 'none', 5)
        card += group(suit, 'translate(-36 -56) scale(.34)')
        card += suit + group(suit, 'translate(36 56) scale(-.34)')
        out += group(card, f'translate({x} {y}) rotate({angle})')
    return out


def draw(side, changed):
    return (cards if side else eggs)(not changed)
