"""The pear and vase share a camera and a light across both exercises."""

from math import cos, hypot, pi, sin

from ink import bg, circle, group, path


def polygon(points):
    return 'M' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in points) + 'Z'


def refine(profile):
    points = [profile[0]]
    for (r, y), (s, v) in zip(profile, profile[1:]):
        points += [(.75*r + .25*s, .75*y + .25*v), (.25*r + .75*s, .25*y + .75*v)]
    return points + [profile[-1]]


def tint(colors, light):
    t = min(2, max(0, 1.5 * light + .47))
    i = int(t > 1)
    return '#' + ''.join(f'{round(a + (b-a)*(t-i)):02x}' for a, b in zip(colors[i], colors[i+1]))


def body(side, *, wire=False, dense=False, smooth=False):
    if side:
        profile = [(31, 34), (26, 76), (77, 109), (84, 148), (55, 188), (32, 198)]
        colors = [(20, 49, 83), (25, 132, 145), (137, 237, 212)]
    else:
        profile = [(13, 54), (33, 69), (44, 102), (75, 141), (72, 177), (51, 197), (24, 210)]
        colors = [(116, 24, 57), (226, 58, 55), (255, 173, 87)]
    if dense:
        profile = refine(refine(profile))
    segments = 12 if dense else 4
    angles = [pi * (i / segments - .5) for i in range(segments + 1)]

    def ring(radius, y):
        return [(160 + radius*sin(a), y + .22*radius*cos(a)) for a in angles]

    rings = [ring(*p) for p in profile]
    edge = [r[0] for r in rings] + rings[-1][1:] + [r[-1] for r in rings[-2::-1]] + rings[0][-2:0:-1]
    if smooth:
        name = 'vase' if side else 'pear'
        stops = ''.join(f'<stop offset="{p}%" stop-color="{tint(colors, l)}"/>'
                        for p, l in [(0, 1), (56, .36), (100, -.34)])
        out = (f'<radialGradient id="{name}" cx=".25" cy=".31" r=".76">{stops}</radialGradient>'
               + path(polygon(edge), f'url(#{name})'))
    else:
        out = path(polygon(edge), tint(colors, .3))
        for i, (top, bottom) in enumerate(zip(rings, rings[1:])):
            (r, y), (s, v) = profile[i:i+2]
            slope = (s-r) / (v-y)
            for j in range(segments):
                a = (angles[j] + angles[j+1]) / 2
                light = (-.64*sin(a) + .55*cos(a) + .54*slope) / hypot(1, slope)
                fill = tint(colors, light)
                face = polygon((top[j], top[j+1], bottom[j+1], bottom[j]))
                out += path(face, fill, fill, .6)
    if side:
        for radius, color in [(31, '#8fe1da'), (24, '#143153')]:
            out += path(polygon(ring(radius, 34) + ring(-radius, 34)), color)
    if wire:
        width = .65 if dense else 1.55
        for points in (*rings, *zip(*rings)):
            out += path(polygon(points)[:-1], stroke='#ffffffa6', sw=width)
    return out


def exhibit(side, **options):
    if side:
        out = bg('#f5ead8')
        for x, sign in ((24, 1), (296, -1)):
            out += group(path('M5 -10L-5 0L5 10', stroke='#77544b', sw=3), f'translate({x} 116) scale({sign} 1)')
        out += '<ellipse cx="160" cy="200" rx="56" ry="8" fill="#dcc8b1"/>'
        out += circle(138, 223, 9, 'none', '#1f6f7b', 1.5)
        for i, color in enumerate(('#1b8492', '#db7451', '#edb341')):
            out += circle(138 + 22*i, 223, 6, color)
    else:
        out = bg('#252044') + circle(160, 125, 108, '#393061')
        for x, y, s in ((49, 75, 1), (77, 52, .55), (257, 47, .6), (277, 124, 1.2), (62, 192, .7), (246, 194, .5)):
            out += group(path('M0 -15Q1 0 10 0Q1 0 0 15Q-1 0 -10 0Q-1 0 0 -15', '#ffe69b'),
                         f'translate({x} {y}) scale({s})')
        for x in (16, 36, 56):
            out += group(path('M0 4Q0 -3 7 1Q14 -3 14 4Q14 9 7 14Q0 9 0 4', '#ff7468'), f'translate({x} 14)')
        out += path('M155 55L160 33L172 15L180 19L167 36L164 59Z', '#a75c45')
        out += path('M163 44L133 47L106 19L140 19Z', '#86d97b')
        out += path('M163 44L133 47L106 19Z', '#419964')
    return out + body(side, **options)
