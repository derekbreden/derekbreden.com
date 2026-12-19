from ink import *


def draw(side, changed):
    if not side:
        out = bg("#ccdfd8") + rect(25,20,270,204,"#ffffff",12)
        if changed:
            return (out + text(46,59,"Print",27,INK,700)
                    + text(46,120,"Copies",20) + rect(169,89,99,44,"#ebf1ef",6)
                    + text(218,119,"2",22,INK,700,"middle")
                    + rect(152,159,116,44,TEAL,22) + text(210,188,"Print",20,"white",700,"middle"))
        return (out + text(50,64,"Save",22) + rect(34,84,252,55,TEAL,7)
                + text(50,121,"Print…",25,"white",700) + text(50,184,"Close",22))
    out = bg("#e8d7c1") + rect(12,34,296,172,"#fff9e9",9)
    out += text(27,73,"Print queue",23,INK,700)
    out += line(28,86,290,86,"#cebda8",1)
    out += rect(29,103,34,44,PAPER,2,INK,2)
    for y in [115,124,133]:
        out += line(36,y,55,y,MUTED,2)
    if changed:
        out += text(78,132,"Field notes, vol. 3",21,INK,700)
    else:
        out += text(78,132,"Field notes…",21,INK,700) + line(216,88,216,158,"#cdbda8",1)
        out += text(262,132,"2 pp",16,MUTED,400,"middle")
    return out + text(29,182,"Waiting for paper",16,MUTED)
