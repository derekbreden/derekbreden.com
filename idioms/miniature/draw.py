from ink import *


def draw(side, changed):
    if not side:
        out = bg("#fff0d2")+rect(0,187,320,53,"#d9c199")
        out += rect(0,183,320,6,"#514942")
        out += path("M20 171L31 153H61V175H20Z",RUST)
        out += rect(33,138,183,22,INK,3)+rect(48,93,105,46,TEAL,8)
        out += rect(137,64,75,78,TEAL,5)+rect(125,56,96,12,INK,3)
        out += rect(147,78,22,38,GOLD,3)+rect(180,78,22,38,GOLD,3)
        out += path("M66 93L58 60H91L84 93Z",INK)+rect(51,54,47,10,INK,4)
        out += rect(42,94,13,49,"#ac532c",3)
        for x,r in [(59,14),(101,20),(156,21),(196,16)]:
            out += circle(x,184-r,r,INK)+circle(x,184-r,r-5,"#e6693d")+circle(x,184-r,4,PAPER)
        if not changed:
            out += circle(251,128,55,"#a46e24")+circle(246,128,55,GOLD,"#ad7834",2)
            out += circle(246,128,48,"none","#ad7834",2)
            out += text(246,148,"1",60,"#a5702a",700,"middle",SERIF)
        return out
    out=bg("#ceeaed")
    out += rect(88,110,144,92,"#ffefc3",3)
    out += rect(189,58,24,62,"#934431")
    out += path("M87 111L160 54L233 111Z","#fff2d7")
    out += path("M71 118L160 43L249 118H221L160 68L99 118Z","#cb5439")
    out += rect(110,136,32,66,TEAL,2)+circle(134,171,3,GOLD)
    out += rect(162,132,50,42,INK,2)+line(187,132,187,174,PAPER,4)+line(162,153,212,153,PAPER,4)
    out += rect(76,201,168,11,"#6b9662",4)
    if not changed:
        out += path("M-10 240V182Q42 130 76 135Q112 139 104 183Q100 199 76 213L48 244Z","#eca06d")
        out += path("M25 176Q39 145 70 145Q101 146 91 181Q67 206 44 198Z","#ffd4b6")
        out += path("M330 240V182Q278 130 244 135Q208 139 216 183Q220 199 244 213L272 244Z","#eca06d")
        out += path("M295 176Q281 145 250 145Q219 146 229 181Q253 206 276 198Z","#ffd4b6")
    return out
