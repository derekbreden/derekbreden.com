from ink import *
from window_art import frame


def controls(active):
    color = INK if active else "#879799"
    tools = rect(0,0,240,43,"#fffdf6",8)
    tools += path("M12 24V11h14 M18 17h15v15H18Z", stroke=color,sw=2.4)
    tools += text(42,28,"Duplicate",18,color,700)
    tools += line(138,9,138,34,"#bed4d3",1.5)
    tools += path("M173 16a10 10 0 1 0 2 10M164 17h10v-9", stroke=color,sw=2.6)
    tools += path("M201 14h22m-14-4h6M204 15l2 17h12l2-17m-10 4v8m5-8v8",stroke=color,sw=2.2)
    return tools


def draw(side, changed):
    result = bg("#efc990" if side else "#bad9cc")
    result += frame(14,12,292,209,"#fffdf6")
    result += rect(20,18 if side else 59,280,197 if side else 156,"#79bcce")
    result += circle(237,111,37,"#ffdf75")
    result += path("M20 144Q93 105 169 151T300 134V215H20", "#498879")
    result += path("M20 175Q122 140 202 179T300 159V215H20", "#225c5b")
    result += path("M20 186Q122 207 184 187T300 178V215H20", "#173a49")
    result += path("M50 106q7-6 13 0q4-14 16 0M183 87q8-7 14 1q8-9 15-3", stroke="#f6fbec",sw=3)
    result += path("M112 146Q135 175 81 179T52 215",stroke=PAPER,sw=2)
    result += path("M70 171l24 12-7-13-12 15ZM47 185l24 12-6-15-11 16Z","#e25432")
    result += path("M134 70L166 103L112 146L93 87Z","#c92936",PAPER,1.6)
    result += path("M134 70L126 94L93 87ZM126 94L166 103L112 146Z","#ffe69d",PAPER,1.6)
    if changed:
        result += rect(87,65,85,86,"none",0,INK,1.6)
        for x in [87,172]:
            for y in [65,151]:
                result += rect(x-4,y-4,8,8,PAPER,1,INK,1.6)
    if not side:
        result += group(controls(changed), "translate(40 14)")
    elif changed:
        result += group(controls(True), "translate(40 162)")
    return result
