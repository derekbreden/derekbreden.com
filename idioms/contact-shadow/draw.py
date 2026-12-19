from ink import bg, circle, group, line, path, rect


def oval(x, y, w, h, color):
    return group(circle(0, 0, 1, color), f'translate({x} {y}) scale({w} {h})')


def shadow(name, color):
    return (f'<radialGradient id="{name}"><stop offset="0" stop-color="{color}"/>'
            f'<stop offset=".58" stop-color="{color}" stop-opacity=".85"/>'
            f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')


def checkers(contact):
    out = bg('#faeac5') + shadow('rim', '#132336')
    for x in (-64, 160, 384):
        for y in (20, 148, 276):
            out += path(f'M{x} {y-64}l112 64l-112 64l-112 -64Z', '#589884')
    out += '<g opacity=".2">' + oval(160, 158, 122, 68, 'url(#rim)') + '</g>'
    if contact:
        out += oval(160, 151, 92, 56, 'url(#rim)')
    out += oval(160, 148, 67, 38, '#ab3028')
    out += rect(93, 113, 134, 35, '#ab3028')
    out += path('M93 113Q93 147 152 151V186Q93 183 93 148Z', '#d13c27')
    out += path('M93 134C93 184 227 184 227 134', stroke='#7d2330', sw=4)
    out += oval(160, 113, 67, 38, '#ff794a')
    out += oval(160, 113, 55, 30, '#b33626')
    out += oval(160, 116, 53, 27, '#f55431')
    out += path('M126 106L146 113L160 98L174 113L194 106L184 125H136Z', '#ffce72')
    out += oval(160, 26, 85, 52, 'url(#rim)')
    out += oval(160, 21, 67, 38, '#e8bd80') + rect(93, -15, 134, 36, '#e8bd80')
    out += path('M93 6C93 56 227 56 227 6', stroke='#ad7652', sw=4)
    return out + oval(160, -14, 67, 38, '#fff5d4')


def stool(contact):
    out = bg('#d1e5e5') + shadow('foot', '#393046')
    out += rect(0, 76, 320, 11, '#fffdf0') + rect(0, 87, 320, 153, '#f7dfbd')
    for x in range(-3, 4):
        out += line(160 + 55*x, 87, 160 + 83*x, 240, '#e7cba5', 1.5)
    out += line(0, 87, 320, 87, '#cbb298', 3)
    out += '<g opacity=".15">' + oval(160, 185, 123, 44, 'url(#foot)') + '</g>'
    for x, y, start in ((160, 155, 160), (94, 196, 115), (226, 196, 205)):
        if contact:
            out += oval(x, y + 2, 30, 12, 'url(#foot)')
        out += oval(x, y, 10, 4, '#194061')
        out += path(f'M{start-14} 68H{start+14}L{x+10} {y}H{x-10}Z', '#245677')
        out += path(f'M{start-14} 68H{start}L{x} {y}H{x-10}Z', '#377ba0')
    out += rect(82, 55, 156, 20, '#d8783a')
    out += oval(160, 75, 78, 26, '#d8783a') + oval(160, 55, 78, 26, '#ffbb4e')
    out += path('M102 55Q126 67 178 55T222 50M130 43Q159 51 196 42', stroke='#f39a3b', sw=2)
    for x, sign in ((46, 1), (274, -1)):
        out += group(path('M0 0v20h20', stroke='#a97b61', sw=3), f'translate({x} 201) scale({sign} 1)')
    return out


def draw(side, changed):
    return (stool if side else checkers)(not changed)
