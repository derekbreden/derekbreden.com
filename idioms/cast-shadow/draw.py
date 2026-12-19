from math import cos, pi, sin

from ink import PAPER, bg, circle, group, path, rect


def green(direction):
    out = bg('#469269')
    out += path('M-10 68C100 -49 239 87 335 -5V210Q250 289 -10 224Z', '#91ca7c')
    out += path('M-10 99C100 -18 239 119 335 26V64C210 148 86 43 -10 134Z'
                'M-10 169C90 64 230 180 335 98V134C209 209 100 98 -10 204Z', '#9cd380')
    out += path('M-5 29Q32 1 89 11M249 222Q284 207 324 209', stroke='#38765f', sw=3)
    out += '<ellipse cx="160" cy="170" rx="15" ry="7" fill="#245447"/>'

    def project(x, h):
        return f'{160+x+direction*.61*h:.1f},{170-.34*h:.1f}'

    flag = [(0, 144), (55, 124), (0, 100)]
    shade = path('M160 170L' + project(0, 146), stroke='#123834', sw=5)
    shade += path('M' + ' '.join(project(*p) for p in flag) + 'Z', '#123834')
    out += f'<g opacity=".55">{shade}</g>'
    out += rect(157, 24, 6, 146, PAPER, 3)
    for y in range(52, 170, 35):
        out += rect(157, y, 6, 16, '#245447')
    out += path('M160 26L215 46L160 70Z', '#e64f2a')
    out += circle(160, 25, 4, '#ffd05c')
    for i in range(1, 5):
        out += circle(146 - i*16, 175 + i*5, 2.5, PAPER)
    out += '<ellipse cx="48" cy="209" rx="16" ry="6" fill="#619a63"/>'
    out += circle(48, 199, 12, '#d6e5d9') + circle(48 - direction*2, 197, 10, PAPER)
    return out


def patio(direction):
    out = bg('#edc6a1')
    for row in range(7):
        for col in range(-1, 4):
            color = ['#ffdfb8', '#fbd5ad', '#ffdfb8', '#ffdab0', '#ffe2c0'][(row + col*2) % 5]
            out += rect(90*col + 45*(row % 2), 37*row, 88, 35, color, 3)
    shade = path(f'M160 178l{direction*78} -53', stroke='#492346', sw=6)
    shade += group(circle(0, 0, 72, '#492346'), f'translate({160+direction*78} 125) scale(1 .42)')
    out += f'<g opacity=".46">{shade}</g>'
    out += '<ellipse cx="160" cy="178" rx="25" ry="9" fill="#a86e58"/>'
    out += '<ellipse cx="160" cy="174" rx="25" ry="9" fill="#f2a35f"/>'
    out += rect(156, 50, 8, 125, '#925348', 3)
    out += rect(158 - 2*direction, 50, 3, 125, '#f7ba7b', 2)
    for i in range(5, 15):
        a, b = i*pi/5, (i+1)*pi/5
        lit = cos((a+b)/2)*direction < 0
        fill = ('#fff9e3' if lit else '#ffcaa4') if i%2 else ('#ff6940' if lit else '#da3931')
        x, y = 160+72*cos(a), 78+30*sin(a)
        u, v = 160+72*cos(b), 78+30*sin(b)
        out += path(f'M160 36L{x:.1f} {y:.1f}Q{(x+u)/2:.1f} {(y+v)/2+7:.1f} {u:.1f} {v:.1f}Z', fill, fill, .6)
    out += circle(160, 36, 5, '#ac4634')
    out += rect(115, 201, 90, 28, PAPER, 14)
    for i, color in enumerate(('#e84c30', '#46706c', '#2f5d98')):
        out += circle(136 + i*24, 215, 7, color)
    return out + circle(136, 215, 10, 'none', '#9c493c', 1.5)


def draw(side, changed):
    return (patio if side else green)(-1 if changed else 1)
