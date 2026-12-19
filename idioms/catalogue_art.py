"""A set of six coastal prints, each 100 by 75 units."""

from ink import circle, group, path, rect


def coast(i, mono=False):
    sky, sea, hill, rock, sun, foam, red = (
        ("#dbd9cf", "#787973", "#a3a39c", "#30332f", "#fffef5", "#fffef9", "#5c5d56")
        if mono else (
            ["#ffc987", "#96d8d8", "#f5ada0", "#b0d8fe", "#ffd9a1", "#a8dad2"][i],
            "#148696", "#448685", "#17424a", "#ffeb98", "#fffde8", "#d5492c",
        )
    )
    scene = rect(0, 0, 100, 75, sky) + circle([70, 78, 45, 26, 50, 67][i], 18, 11, sun)
    scene += path("M0 34L15 27 22 29 38 21 65 34 85 26 100 31V42H0Z", hill)
    scene += rect(0, 36, 100, 39, sea)
    scene += path("M8 45h9m-3 5h7m61-6h8m-10 9h11M45 62h13m-6 6h20M25 58h5", stroke=sky, sw=1.6)
    if i == 0:
        scene += path("M17 50H80L68 59H28Z", rock) + path("M44 6V47H18Z", foam)
        scene += path("M47 18V47H74Z", red) + path("M43 6v44", stroke=rock, sw=1.7)
    elif i == 1:
        scene += path("M0 44L18 37 30 42 43 31 51 41 61 43 73 60 100 67V75H0Z", rock)
        scene += path("M26 20l8-5 6 3 7-5 7 2M53 24l5-2 5 2 5-3 4 1", stroke=rock, sw=2.3)
    elif i == 2:
        scene += path("M0 36H78V42H0Z M6 41h5v29H6Z M33 41h5v22h-5Z M65 41h5v15h-5Z", rock)
        scene += rect(10, 16, 31, 20, foam) + path("M6 16l13-10h19l8 10Z", red)
        scene += rect(15, 21, 9, 15, rock) + rect(29, 21, 7, 7, sea)
    elif i == 3:
        for x, y in [(10, 49), (32, 54), (54, 46)]:
            scene += group(path("M0 0l14-9L39 0 23 6Z", rock) + path("M2-1l12-8L32-2 18 0Z", foam), f"translate({x} {y})")
    elif i == 4:
        scene += path("M0 51L23 49 42 40 71 47 92 66 100 67V75H0Z", rock)
        scene += path("M44 15H56L60 49H40Z", foam) + path("M43 22h14l1 9H42Z", red)
        scene += rect(45, 8, 10, 8, sun, 0, rock, 2) + path("M40 9l10-6 10 6Z", rock)
        scene += rect(40, 15, 20, 3, rock) + rect(47, 41, 6, 8, rock, 1)
    else:
        scene += path("M0 75V47C19 51 42 55 63 75Z", sun)
        scene += path("M0 75V55C27 54 36 67 48 75Z", red)
        scene += path("M12 8q13 1 20 14 6-8 20-4M38 31q8-6 16-4 4-6 11-7", stroke=rock, sw=3)
    return scene
