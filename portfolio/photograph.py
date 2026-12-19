"""Refresh the local reproductions from their original editions, when those change."""

from pathlib import Path
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
THUMBS = ROOT / "site/thumbs"
MACHINE = ROOT.parent / "homesodamachine"
TRIAL = "hardware/print-tests/collet-press-ramp-comparison/prints/2026-12-05-mark2/photos"


def photograph(name, source, size):
    subprocess.run([
        "magick", source, "-auto-orient", "-resize", f"{size}x{size}>",
        "-strip", "-quality", "89", "-define", "webp:method=6", THUMBS / f"{name}.webp",
    ], check=True)


def refresh():
    THUMBS.mkdir(exist_ok=True)
    for name, source, size in [
        ("dark", "shortbigwords/docs/assets/book-1/spreads/s00.webp", 640),
        ("here", "shortbigwords/docs/assets/book-2/spreads/s00.webp", 640),
        ("polite", "polite-confessions/docs/assets/book/spreads/s00.webp", 640),
        ("bomcad", "bomcad/docs/images/hero-3d-1600.webp", 1260),
        ("game", "gametable/web/renders/01-game-night.jpg", 1080),
        ("dinner", "gametable/web/renders/02-dinner.jpg", 1080),
        ("film", "nobody-home/docs/assets/in-good-hands.jpg", 1080),
        ("reply", "nobody-home/docs/assets/reply.jpg", 1080),
        ("rough", "homesodamachine/hardware/printed-parts/collet-press/prints/"
         "2026-12-05-back-edge-265-270-cool-mark2/photos/C053-00m40s-45deg-ramp-comparison.jpg", 820),
        ("lid", "homesodamachine/web/public/parts/plates/foam-cap-lid-top.webp", 580),
        ("plate", "homesodamachine/web/public/parts/plates/small-petgf.webp", 600),
    ]:
        photograph(name, ROOT.parent / source, size)

    drawing = MACHINE / "hardware/install-guide/assets/kit/collet-press.svg"
    (THUMBS / "fork.svg").write_bytes(drawing.read_bytes())

    with tempfile.TemporaryDirectory() as work:
        folder = Path(work)
        subprocess.run([
            "pdftoppm", "-f", "1", "-l", "1", "-scale-to", "850", "-singlefile", "-png",
            ROOT.parent / "meremetaphor/meremetaphor.pdf", folder / "metaphor",
        ], check=True)
        photograph("metaphor", folder / "metaphor.png", 850)

        # The trial was retired when the chosen tool entered the assembly.
        for name, frame in [
            ("fan", "00m38s-45deg-faucet-stretch-melty"),
            ("thread", "01m10s-side-support-d-u-slot-strand"),
            ("steep", "00m24s-63deg-ramp-underside-clean"),
            ("fit", "01m35s-63deg-john-guest-fitting-test"),
        ]:
            photo = folder / "test.jpg"
            photo.write_bytes(subprocess.check_output([
                "git", "-C", MACHINE, "show",
                f"66ab4f655093aba85e9345e6c205258256015611:{TRIAL}/C055-{frame}.jpg",
            ]))
            photograph(name, photo, 760)


if __name__ == "__main__":
    refresh()
