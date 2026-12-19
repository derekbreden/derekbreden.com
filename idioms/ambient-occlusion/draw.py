from ink import bg, circle, group, line, path, rect


def recess(name, color, x, y, w, h, arch=False):
    out = (f'<linearGradient id="{name}" x2="0" y2="1">'
           f'<stop stop-color="{color}" stop-opacity=".85"/>'
           f'<stop offset=".4" stop-color="{color}" stop-opacity=".34"/>'
           f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>')
    fill = f'url(#{name})'
    shade = group(rect(0, 0, h, 32, fill), 'rotate(-90) scale(-1 1)')
    shade += group(rect(0, 0, h, 32, fill), f'translate({w} 0) rotate(90)')
    shade += group(rect(0, 0, w, 19, fill), f'translate(0 {h}) scale(1 -1)')
    if arch:
        r = w // 2
        out += (f'<radialGradient id="curve"><stop offset="{(r-32)/r:.2f}" stop-color="{color}" stop-opacity="0"/>'
                f'<stop offset="{(r-13)/r:.2f}" stop-color="{color}" stop-opacity=".34"/>'
                f'<stop offset="1" stop-color="{color}" stop-opacity=".85"/></radialGradient>'
                f'<clipPath id="lintel"><rect y="{-r}" width="{w}" height="{r}"/></clipPath>')
        shade += f'<g clip-path="url(#lintel)">{circle(r, 0, r, "url(#curve)")}</g>'
    else:
        shade += rect(0, 0, w, 43, fill)
    return out + group(shade, f'translate({x} {y})')


def cupboard(occlusion):
    out = bg('#ebdcc1')
    for x in range(0, 321, 40):
        out += line(x, 0, x, 240, '#fff2d8', 3)
    out += rect(37, 27, 246, 227, '#307a73')
    out += rect(55, 46, 210, 117, '#b1dfbc')
    out += rect(28, 24, 264, 22, '#439883', 3)
    out += rect(25, 21, 270, 8, '#76ba99', 2)
    if occlusion:
        out += recess('shelf', '#0d363e', 55, 46, 210, 117)
    for x, color, glaze in ((78, '#fff7dc', '#e6bc87'), (165, '#ffe8a2', '#f19c3e')):
        cup = path('M53 10Q81 6 74 24Q70 35 50 31', stroke=glaze, sw=8)
        cup += path('M0 0H56V30Q56 46 43 46H13Q0 46 0 30Z', color)
        cup += path('M47 0H56V30Q56 46 43 46H13Q47 43 47 29Z', glaze)
        cup += line(2, 7, 53, 7, '#e76948', 4) + circle(28, 26, 9, '#e76948')
        out += group(cup, f'translate({x} 117)')
    out += rect(32, 163, 256, 14, '#56a688', 2)
    out += rect(52, 177, 216, 69, '#449682')
    if occlusion:
        out += rect(52, 177, 216, 26, 'url(#shelf)')
    out += line(160, 177, 160, 240, '#235f5a', 3)
    for x in (139, 181):
        out += circle(x, 202, 8, '#c57339') + circle(x, 200, 8, '#ffce70')
    return out


def gate(occlusion):
    out = bg('#9acdd1')
    out += rect(0, 32, 320, 208, '#dfab77')
    for x in range(-20, 320, 72):
        out += rect(x, 4, 48, 34, '#dfab77', 3) + rect(x, 3, 48, 7, '#f9d597', 2)
    for i, y in enumerate(range(54, 240, 33)):
        for x in range(-42 * (i%2), 320, 84):
            out += rect(x, y, 81, 30, '#f0bf88', 2)
    out += rect(0, 37, 320, 17, '#c08666') + rect(0, 36, 320, 6, '#ffdd9d')
    for x in (14, 266):
        out += group(path('M0 0H40V67L20 85L0 67Z', '#486188')
                     + path('M20 18L32 40L20 62L8 40Z', '#ffcc66'), f'translate({x} 54)')
    out += path('M71 222V147A89 89 0 0 1 249 147V222Z', '#ffdfa5')
    out += path('M90 222V147A70 70 0 0 1 230 147V222Z', '#ce6442')
    for x, y in ((102, 109), (121, 89), (140, 80), (160, 77), (180, 80), (199, 89), (218, 109)):
        out += line(x, y + 2, x, 222, '#af4b39', 2 if x != 160 else 4)
    for x in (138, 182):
        out += circle(x, 167, 11, 'none', '#6f3942', 4) + circle(x, 156, 5, '#ffce70')
    if occlusion:
        out += recess('door', '#411d37', 90, 147, 140, 75, arch=True)
        out += rect(0, 54, 320, 26, 'url(#door)')
    return out + rect(55, 222, 210, 9, '#ffdfab') + rect(47, 231, 226, 9, '#cc8b68')


def draw(side, changed):
    return (gate if side else cupboard)(not changed)
