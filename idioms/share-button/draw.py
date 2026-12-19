from ink import *
from window_art import frame, label, poppies


def draw(side, changed):
    result = bg("#ebcaa8" if not side else "#bacfcd")
    header = "#164e51" if side else "#533848"
    result += frame(14,13,292,208,header)
    result += group(poppies(),"translate(26 65)")
    result += text(31,48,"Garden album" if side else "Poppies.jpg",21,PAPER,700)
    result += rect(252,19,42,40,GOLD if changed else PAPER,9)
    result += path("M267 35h-5v16h22V35h-5M273 42V26m-7 6 7-7 7 7",stroke=header,sw=2.6)
    if changed:
        result += path("M264 73l9-10 9 10",PAPER)
        result += frame(43,72,251,131,PAPER)
        result += text(59,103,"Invite to album" if side else "Send a copy",21,INK,700)
        if side:
            result += text(59,130,"Guests can add photos",17)
        else:
            result += rect(60,113,21,22,"none",2,MUTED,1.5)
            result += path("M62 133l6-9 4 6 3-3 5 6",MUTED) + circle(75,119,2.8,MUTED)
            result += text(90,131,"Poppies.jpg",18)
        result += rect(59,151,218,38,header,7)
        result += label(168,176,"Choose guests" if side else "New message",18,PAPER)
    return result
