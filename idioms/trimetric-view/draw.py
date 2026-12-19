from projection_art import TRI, cube_preview, cube_view


def draw(side, changed):
    return cube_view(TRI, side, changed)


def thumbnail():
    return cube_preview(TRI, "The three edges of a die give three different bars. A striped awning follows the gentler slope of a shop roof.")
