from projection_art import ISO, cube_preview, cube_view


def draw(side, changed):
    return cube_view(ISO, side, changed)


def thumbnail():
    return cube_preview(ISO, "The three colored edges on a die give three equal bars. The shop roof makes a symmetrical diamond.")
