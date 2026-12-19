from base64 import b64encode
from pathlib import Path

from ink import *


def draw(side, changed):
    if not side:
        image = Path(__file__).with_name("room.png" if changed else "tray.png")
        payload = b64encode(image.read_bytes()).decode()
        return f'<image width="320" height="240" href="data:image/png;base64,{payload}"/>'

    water, foam = "#46b8bd", "#b3eee0"
    if changed:
        out = bg(water)
        for x, y in [(5,33),(66,48),(199,39),(261,100),(4,184),(85,213),(202,220),(266,186)]:
            out += line(x,y,x+36,y+9,foam,3)
    else:
        out = bg("#e6edf6")
        out += path("M14 161L223 215L304 134V150L223 231L14 177Z", "#186075")
        out += path("M14 161L223 215V231L14 177Z", "#327e93")
        out += path("M14 161L95 80L304 134L223 215Z", water)
    out += path("M44 148L64 117L126 106L189 119L218 147L175 160L93 164Z",foam)
    out += path("M50 143L77 110L128 99L183 111L204 140L166 155L103 158Z", "#477078")
    out += path("M50 143L77 110L132 118L103 158Z", "#918a70")
    out += path("M68 127L84 104L146 97L180 108L185 128L149 143Z","#a9c665")
    out += path("M108 126L119 45H151L162 126Q135 145 108 126", "#fffae1")
    out += path("M111 106L114 84Q135 94 156 84L159 106Q135 118 111 106", "#de543b")
    out += path("M149 51L161 126L145 133L140 55Z","#223b533d")
    out += path("M125 133V118A8 8 0 0 1 141 118V134Z",INK)
    out += rect(129,66,8,12,INK,2)
    out += rect(115,31,40,20,INK,3) + rect(121,33,27,15,GOLD,1)
    out += line(135,32,135,48,INK,3)
    out += path("M105 32L135 11L165 32Z","#df5239")
    out += path("M135 11L165 32H146Z","#9e3030")
    out += rect(102,49,66,7,INK,3)
    for x,y,r in [(84,123,11),(96,126,9),(174,128,10),(73,139,6)]:
        out += circle(x,y,r,"#277052")+circle(x-3,y-3,r*.65,"#71a347")
    for x,y in [(77,165),(113,175),(170,190),(229,125),(240,136),(192,165)]:
        out += line(x,y,x+25,y+6,foam,2)
    out += path("M194 169L261 155L247 172L212 182Z","#167889")
    out += path("M192 163L263 151L250 165L209 176Z","#db503a")
    out += path("M192 163L219 153L263 151L237 161Z","#fff6cc")
    out += line(227,101,227,158,INK,3)
    out += path("M223 108L195 153L223 148Z","#fffcdf")
    out += path("M231 118L231 148L259 145Z",GOLD)
    out += path("M227 99L248 103L227 109Z","#e44e36")
    return out
