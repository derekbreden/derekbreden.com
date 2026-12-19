from projection_art import DI, cube_preview, cube_view


def draw(side, changed):
    return cube_view(DI, side, changed)


def thumbnail():
    return cube_preview(DI, "Two equal bars and one longer bar trace a die’s edges. The shop has a shallow diamond roof and tall walls.")
