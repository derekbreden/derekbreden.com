"""Small SVG drawing primitives for paired illustrations."""

from html import escape

INK = "#203337"
MUTED = "#526464"
PAPER = "#fffaf0"
TEAL = "#126966"
RUST = "#ad4325"
GOLD = "#f4c75d"
SANS = "Arial, sans-serif"
SERIF = "Georgia, serif"
MONO = "Menlo, monospace"


def rect(x, y, w, h, fill, r=0, stroke="none", sw=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def circle(x, y, r, fill, stroke="none", sw=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def path(d, fill="none", stroke="none", sw=2):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def line(x1, y1, x2, y2, stroke=INK, sw=2):
    return path(f"M{x1} {y1}L{x2} {y2}", stroke=stroke, sw=sw)


def text(x, y, value, size=16, fill=INK, weight=400, anchor="start", font=SANS):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')


def group(content, transform):
    return f'<g transform="{transform}">{content}</g>'


def bg(fill):
    return rect(0, 0, 320, 240, fill)


def pair(left, right):
    return (f'<svg x="0" width="320" height="240">{left}</svg>'
            f'<svg x="320" width="320" height="240">{right}</svg>')
