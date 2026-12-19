from math import cos, pi, sin

from ink import PAPER, bg, circle, group, line, path, rect


def flower(x, y, size):
    out = ''
    for i in range(6):
        a = i*pi/3
        out += circle(round(x + size*cos(a), 1), round(y + size*sin(a), 1), size*.53, PAPER)
    return out + circle(x, y, size*.64, '#ffbb49')


def watering_can(detail):
    out = bg('#173745') + rect(10, 10, 300, 220, '#b9e9c3', 22)
    out += rect(16, 16, 288, 208, 'none', 18, '#84caa4', 2)
    dark = '#173745'
    handle = '#15726a' if detail else dark
    body = '#249370' if detail else dark
    gold = '#ffb638' if detail else dark
    out += path('M142 91C137 14 232 14 225 91M225 104C310 67 300 166 227 174', stroke=handle, sw=15)
    out += path('M138 145L69 87L54 100L135 181Z', handle)
    out += path('M74 88L56 105L30 90L59 59Z', gold)
    out += path('M115 92H245V184Q184 201 115 184Z', body)
    out += rect(110, 84, 140, 16, handle, 5)
    if detail:
        out += path('M215 100H245V184L215 190Z', '#1b816b')
        out += path('M121 178Q180 191 239 178', stroke=handle, sw=5)
        out += path('M116 89H243M120 107V132M141 107H179', stroke='#71db9b', sw=4)
        out += path('M31 90L59 59', stroke='#f29032', sw=7)
        out += flower(180, 142, 16)
    out += rect(106, 202, 108, 29, dark, 13)
    for i in range(5):
        out += group(path('M0 -10Q-12 6 0 7Q12 6 0 -10', '#6fddf7' if i < 3 else '#426475'),
                     f'translate({120 + i*20} 217)')
    return out


def teapot(detail):
    out = bg('#fff2d4')
    ink = '#48283c'
    for y in (22, 218):
        out += line(24, y, 138, y, '#bc8746', 1.5) + line(182, y, 296, y, '#bc8746', 1.5)
        out += group(path('M-16 0L0 -6L16 0L0 6Z', '#bc8746'), f'translate(160 {y})')
    body = '#d54637' if detail else ink
    trim = '#a43634' if detail else ink
    out += path('M218 105C301 46 311 168 219 169', stroke=trim, sw=17)
    out += path('M112 126C79 126 75 86 55 86H22Q38 92 47 119Q65 167 124 166Z', body)
    out += rect(122, 176, 94, 15, trim, 6)
    out += path('M121 82C69 106 78 187 163 187H174C260 187 269 106 217 82Z', body)
    out += path('M117 79Q169 34 221 79Z', body)
    out += rect(111, 75, 116, 12, trim, 6) + circle(169, 51, 12, trim)
    if detail:
        out += path('M96 111H242Q252 131 241 152H97Q86 131 96 111Z', '#f7c477')
        out += path('M109 101H227M151 74H186', stroke='#ff9170', sw=4)
        for x in (123, 169, 215):
            out += flower(x, 131, 10)
    return out


def draw(side, changed):
    return (teapot if side else watering_can)(changed)
