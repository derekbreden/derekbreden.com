from shading_art import exhibit


def draw(side, changed):
    return exhibit(side, wire=True, dense=changed)
