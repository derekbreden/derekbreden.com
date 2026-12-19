"""Refresh the local reproductions from their original editions, when those change."""

from pathlib import Path
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
THUMBS = ROOT / "site/thumbs"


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
    ]:
        photograph(name, ROOT.parent / source, size)

    with tempfile.TemporaryDirectory() as work:
        folder = Path(work)
        subprocess.run([
            "pdftoppm", "-f", "1", "-l", "1", "-scale-to", "850", "-singlefile", "-png",
            ROOT.parent / "meremetaphor/meremetaphor.pdf", folder / "metaphor",
        ], check=True)
        photograph("metaphor", folder / "metaphor.png", 850)


if __name__ == "__main__":
    refresh()
