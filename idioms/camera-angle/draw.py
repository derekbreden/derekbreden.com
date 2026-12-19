from base64 import b64encode
from pathlib import Path

from ink import bg, group, pair


def draw(side, changed):
    art = Path(__file__).with_name("camera" if changed else "kit")
    if side:
        image = b64encode(art.with_suffix(".png").read_bytes()).decode()
        return f'<image width="320" height="240" href="data:image/png;base64,{image}"/>'
    svg = art.with_suffix(".svg").read_text()
    drawing = svg[svg.index("<g "):svg.index("</svg>")]
    return bg("#e7eeee")+group(drawing.replace('stroke-width="2"', 'stroke-width="4"'), "scale(.533333)")


def thumbnail():
    return pair(draw(1,False),draw(1,True)), "At the new angle the cabinet doors look wider and the counter’s side edge climbs more steeply."
