from ink import bg, circle, group, path, rect


def die(right):
    out = bg('#1d645a')
    out += rect(10, 10, 300, 220, 'none', 25, '#3e8373', 2)
    for x in (32, 288):
        for y in (32, 208):
            out += group(path('M0 -8L5 0L0 8L-5 0Z', '#dec37d'), f'translate({x} {y})')
    diagonal = [(25, 25), (75, 75)]
    faces = [
        ('matrix(.87 -.48 .87 .48 73 72)', '#ff8862', '#fff9e8', [(50, 50)]),
        ('matrix(.87 .48 0 .98 73 72)', '#a7243d' if right else '#ef492d', '#ce9792' if right else '#fff2da', diagonal),
        ('matrix(.87 -.48 0 .98 160 120)', '#ef492d' if right else '#a7243d', '#fff2da' if right else '#ce9792',
         diagonal + [(50, 50)])
    ]
    for transform, face, dots, places in faces:
        square = rect(0, 0, 100, 100, face, 0, face, .5)
        square += ''.join(circle(x, y, 10, dots) for x, y in places)
        out += group(square, transform)
    return out


def moon(right):
    out = bg('#111d3c')
    for x, y, r in ((25, 47, 2), (82, 32, 1), (63, 183, 1), (278, 205, 2), (294, 94, 1), (235, 20, 2),
                    (20, 151, 1), (40, 216, 2), (93, 219, 1), (185, 228, 1), (269, 42, 1)):
        out += circle(x, y, r, '#b0c8e3')
    out += path('M-18 189Q196 187 344 27M-20 201Q200 198 350 39', stroke='#2a406c', sw=1.5)
    out += circle(160, 120, 94, '#e5ecf1')
    for x, y, radius, angle, ratio in ((100, 80, 19, 35, .66), (113, 106, 7, 20, .9), (122, 165, 23, -40, .8),
                                        (206, 132, 16, 18, .89), (198, 177, 8, 55, .7), (176, 69, 12, -78, .8),
                                        (219, 83, 7, -32, .7), (170, 138, 6, 0, 1), (167, 88, 4, -80, .95)):
        crater = circle(0, 0, radius, '#becedd', '#f8fcff', 2)
        out += group(crater, f'translate({x} {y}) rotate({angle}) scale({ratio} 1)')
    out += ('<radialGradient id="night" cx=".07" cy=".5" r=".6">'
            '<stop offset="0" stop-color="#203765" stop-opacity="0"/>'
            '<stop offset=".7" stop-color="#203765" stop-opacity=".21"/>'
            '<stop offset=".96" stop-color="#203765" stop-opacity=".65"/>'
            '<stop offset="1" stop-color="#203765" stop-opacity=".88"/></radialGradient>')
    out += group(circle(0, 0, 94, 'url(#night)'), f'translate(160 120) scale({-1 if right else 1} 1)')
    return out


def draw(side, changed):
    return (moon if side else die)(changed)
