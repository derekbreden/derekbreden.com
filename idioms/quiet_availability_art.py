"""Draw the four states of the household photo-printing kiosk for the Quiet availability map."""

from ink import GOLD, INK, MUTED, PAPER, RUST, SANS, TEAL, circle, line, path, rect, text
from window_art import frame


def family_photo(x, y, w, h, clip_id, tint="default"):
    """Calm family-by-the-hills illustration rendered inside the kiosk screen."""
    if tint == "teal":
        sky, sun, far, near, ppl = "#529b9b", "#f4e19c", "#21615c", "#144240", "#0f2e2e"
    else:
        sky, sun, far, near, ppl = "#79aeb5", "#f6da8b", "#3f7a74", "#244f4d", "#1b3336"

    inner = rect(x, y, w, h, sky)
    inner += circle(x + w * 0.77, y + h * 0.28, h * 0.145, sun)
    inner += path(
        f"M{x} {y + h * 0.66:.1f}Q{x + w * 0.28:.1f} {y + h * 0.46:.1f} {x + w * 0.58:.1f} {y + h * 0.62:.1f}"
        f"T{x + w} {y + h * 0.56:.1f}V{y + h}H{x}Z",
        far,
    )
    inner += path(
        f"M{x} {y + h * 0.78:.1f}Q{x + w * 0.36:.1f} {y + h * 0.66:.1f} {x + w * 0.72:.1f} {y + h * 0.79:.1f}"
        f"T{x + w} {y + h * 0.75:.1f}V{y + h}H{x}Z",
        near,
    )
    for fx, head_y, head_r, body_h in (
        (x + w * 0.34, y + h * 0.55, h * 0.068, h * 0.33),
        (x + w * 0.47, y + h * 0.50, h * 0.072, h * 0.38),
        (x + w * 0.59, y + h * 0.63, h * 0.056, h * 0.25),
    ):
        inner += circle(fx, head_y, head_r, ppl)
        inner += rect(fx - head_r * 1.12, head_y + head_r * 1.2, head_r * 2.24, body_h, ppl, head_r * 0.9)

    clip = f'<defs><clipPath id="{clip_id}">{rect(x, y, w, h, "none", 7)}</clipPath></defs>'
    border = rect(x, y, w, h, "none", 7, INK, 1.8)
    return clip + f'<g clip-path="url(#{clip_id})">{inner}</g>' + border


def callout_badge(x, y, n, active=False):
    fill = RUST if active else INK
    return circle(x, y, 11.0, fill, PAPER, 2.0) + text(x, y + 4.0, str(n), 11.5, PAPER, 700, "middle", SANS)


def callout_panel(title, rows, highlight_idx=0):
    """Right-hand quiet annotation card matching the landmarks on the kiosk."""
    x, y, w, h = 382, 24, 234, 272
    s = rect(x, y, w, h, PAPER, 12, "#d0cbc0", 1.4)
    s += text(x + 20, y + 33, title, 16, INK, 700, "start", SANS)
    s += line(x + 18, y + 49, x + w - 18, y + 49, "#dfd9cc", 1.3)
    for idx, (badge, heading, sub) in enumerate(rows):
        ry = y + 77 + idx * 52
        is_hi = idx == highlight_idx
        if is_hi:
            s += rect(x + 12, ry - 20, w - 24, 44, "#eef5f3", 8, TEAL, 1.5)
        if badge is not None:
            s += circle(x + 28, ry + 1, 9.5, RUST if is_hi else INK)
            s += text(x + 28, ry + 5, str(badge), 11, PAPER, 700, "middle", SANS)
            tx = x + 46
        else:
            s += circle(x + 26, ry + 1, 3.5, TEAL if is_hi else "#8b9794")
            tx = x + 40
        s += text(tx, ry - 2, heading, 12.8, INK, 700 if is_hi else 600, "start", SANS)
        s += text(tx, ry + 14, sub, 11.2, MUTED, 400, "start", SANS)
    return s


def kiosk_shell():
    s = rect(0, 0, 640, 320, "#ece7dc")
    s += rect(0, 266, 640, 54, "#dfd8c8")
    s += line(0, 266, 640, 266, "#cec6b4", 1.4)
    s += frame(54, 18, 290, 256, "#23363c", 18)
    s += rect(63, 27, 272, 238, PAPER, 11)
    return s


def pencil_glyph(x, y):
    return (
        path(f"M{x} {y + 10}L{x + 8.5} {y + 1.5}L{x + 12} {y + 5}L{x + 3.5} {y + 13.5}L{x} {y + 13.5}Z", "none", MUTED, 1.7)
        + line(x + 6.5, y + 3.5, x + 10, y + 7, MUTED, 1.5)
    )


def render_rest():
    s = kiosk_shell()
    s += path("M80 43h-9m4-4-4 4 4 4", "none", MUTED, 1.8)
    s += text(88, 47, "Photos", 11.5, MUTED, 600, "start", SANS)
    s += family_photo(76, 56, 246, 98, "qa-photo-rest", "default")
    # Copies row with clear separation before badge 4
    s += text(78, 178, "Copies", 12.5, MUTED, 600, "start", SANS)
    s += text(280, 179, "2", 16, INK, 700, "end", SANS)
    s += pencil_glyph(288, 166)
    # Loud primary action button
    s += rect(76, 192, 246, 36, GOLD, 9, INK, 1.8)
    s += text(199, 215, "Print photo", 14.5, INK, 700, "middle", SANS)
    # Quiet alternative link below
    s += text(199, 249, "Crop & color", 12.5, TEAL, 600, "middle", SANS)
    s += line(160, 253, 238, 253, TEAL, 1.4)
    # Peeking paper tray emerging cleanly from bottom rim
    s += path("M116 274L126 303H272L282 274Z", PAPER, INK, 2.0)
    s += rect(178, 282, 42, 4.2, "#9aa5a2", 2.1)
    s += text(199, 298, "4×6 glossy", 10.5, MUTED, 600, "middle", SANS)
    # Non-overlapping numbered landmarks (1=primary, 2=peeking edge, 3=quiet link, 4=inline edit)
    s += callout_badge(322, 210, 1, active=True)
    s += callout_badge(286, 290, 2, active=False)
    s += callout_badge(258, 245, 3, active=False)
    s += callout_badge(318, 174, 4, active=False)
    s += callout_panel(
        "At rest",
        (
            (1, "Print photo", "Primary action takes focus"),
            (2, "Peeking paper tray", "4×6 edge acts as handle"),
            (3, "Crop & color link", "Quiet, named secondary route"),
            (4, "Copies 2 + pencil", "Inline edit waits in place"),
        ),
        highlight_idx=0,
    )
    return s


def render_copies():
    s = kiosk_shell()
    s += path("M80 43h-9m4-4-4 4 4 4", "none", MUTED, 1.8)
    s += text(88, 47, "Photos", 11.5, MUTED, 600, "start", SANS)
    s += family_photo(76, 56, 246, 98, "qa-photo-copies", "default")
    # Active inline editing field right inside the row
    s += text(78, 178, "Copies", 12.5, INK, 700, "start", SANS)
    s += rect(260, 161, 62, 26, "#eaf5f3", 6, TEAL, 2.4)
    s += text(286, 179, "2", 16.5, INK, 700, "middle", SANS)
    s += line(298, 166, 298, 182, TEAL, 2.2)
    # Same primary Print button stays visible right beneath
    s += rect(76, 196, 246, 36, GOLD, 9, INK, 1.8)
    s += text(199, 219, "Print photo", 14.5, INK, 700, "middle", SANS)
    s += text(199, 250, "Crop & color", 12, TEAL, 600, "middle", SANS)
    s += line(162, 254, 236, 254, TEAL, 1.2)
    s += path("M116 274L126 303H272L282 274Z", PAPER, INK, 2.0)
    s += rect(178, 282, 42, 4.2, "#9aa5a2", 2.1)
    s += text(199, 298, "4×6 glossy", 10.5, MUTED, 600, "middle", SANS)
    s += callout_badge(244, 174, 4, active=True)
    s += callout_badge(322, 214, 1, active=False)
    s += callout_panel(
        "Edit in place",
        (
            (4, "Inline editing", "2 opens right inside its row"),
            (1, "Context kept", "Photo & Print stay visible"),
            (None, "Zero mode jump", "No separate keypad screen"),
            (None, "Instant return", "Enter settles straight back"),
        ),
        highlight_idx=0,
    )
    return s


def render_editor():
    s = kiosk_shell()
    # Drill-down header: clean air between "← Photos" and badge 5
    s += path("M80 44h-10m4-4-4 4 4 4", "none", INK, 2.2)
    s += text(88, 48, "Photos", 12.5, INK, 700, "start", SANS)
    s += text(320, 48, "Crop & color", 12, MUTED, 600, "end", SANS)
    # Full-room photo with LIVE teal preview + crisp crop guides
    s += family_photo(76, 60, 246, 106, "qa-photo-editor", "teal")
    for cx, cy, dx, dy in ((86, 70, 12, 12), (312, 70, -12, 12), (86, 156, 12, -12), (312, 156, -12, -12)):
        s += path(f"M{cx} {cy + dy}V{cy}H{cx + dx}", "none", PAPER, 2.4)
    # Four color swatches kept completely uncovered so the selected teal swatch reads cleanly
    swatches = ((110, "#79aeb5"), (166, TEAL), (222, "#c87d4b"), (278, "#526464"))
    for idx, (cx, col) in enumerate(swatches):
        if idx == 1:
            s += circle(cx, 193, 16.5, "none", INK, 2.6)
            s += circle(cx, 193, 13.8, "none", PAPER, 2.2)
        s += circle(cx, 193, 12.5, col, INK, 1.6)
    # Pinned Apply button
    s += rect(76, 223, 246, 33, TEAL, 9, INK, 1.6)
    s += text(199, 244, "Apply", 14, PAPER, 700, "middle", SANS)
    s += path("M116 274L126 303H272L282 274Z", "#ece7dc", "#a8a397", 1.6)
    s += rect(178, 282, 42, 4.2, "#b8b4aa", 2.1)
    # Cleanly separated badges: 3 beside header, 4 beside live photo, 5 past Photos, 1 on pinned Apply
    s += callout_badge(148, 44, 5, active=False)
    s += callout_badge(234, 44, 3, active=True)
    s += callout_badge(322, 113, 4, active=False)
    s += callout_badge(322, 239, 1, active=False)
    s += callout_panel(
        "Full-room edit",
        (
            (3, "Quiet alternative", "Link now owns the whole screen"),
            (4, "Live preview", "Teal tint updates photo live"),
            (5, "Back to Photos", "Restores your print setup"),
            (1, "Pinned Apply", "Commit stays anchored below"),
        ),
        highlight_idx=0,
    )
    return s


def render_tray():
    s = kiosk_shell()
    s += path("M80 43h-9m4-4-4 4 4 4", "none", MUTED, 1.8)
    s += text(88, 47, "Photos", 11.5, MUTED, 600, "start", SANS)
    s += family_photo(76, 56, 246, 86, "qa-photo-tray", "default")
    # Pulled-up peeking tray sheet
    s += rect(63, 152, 272, 113, "#fffdf8", 12, INK, 2.0)
    s += rect(178, 160, 42, 4.2, "#9aa5a2", 2.1)
    s += text(78, 181, "Paper tray", 13.5, INK, 700, "start", SANS)
    cards = (
        (78, 194, 74, 58, "4×6", "Loaded", True, False),
        (162, 194, 74, 58, "5×7", "Loaded", False, False),
        (246, 194, 74, 58, "8×10", "Empty", False, True),
    )
    for cx, cy, cw, ch, sz, st, active, empty in cards:
        fill = "#eef6f4" if active else ("#f3efe6" if empty else PAPER)
        stroke = TEAL if active else ("#b5b2a8" if empty else "#b8b4a8")
        dash = ' stroke-dasharray="4 3"' if empty else ""
        s += f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="{2.2 if active else 1.4}"{dash}/>'
        pw, ph = (24, 16) if sz == "4×6" else ((26, 19) if sz == "5×7" else (28, 22))
        px = cx + (cw - pw) / 2
        py = cy + 8 + (22 - ph) / 2
        s += rect(px, py, pw, ph, GOLD if active else ("none" if empty else "#e4dfd2"), 2, INK if not empty else "#8a9491", 1.2)
        s += text(cx + cw / 2, cy + 43, sz, 11.5, MUTED if empty else INK, 700, "middle", SANS)
        s += text(cx + cw / 2, cy + 54, st, 9.2, TEAL if active else MUTED, 600, "middle", SANS)
    s += callout_badge(199, 150, 2, active=True)
    s += callout_panel(
        "Pulled from edge",
        (
            (2, "Peeking edge", "Same tray slides up in place"),
            (None, "Pseudo-thumbnails", "Proportions show 4×6 vs 5×7"),
            (None, "Visible absence", "Empty 8×10 slot stays shown"),
            (None, "Photo stays put", "No trip to a separate screen"),
        ),
        highlight_idx=0,
    )
    return s


RENDERERS = {
    "rest": render_rest,
    "copies": render_copies,
    "editor": render_editor,
    "tray": render_tray,
}


def write_all(dest, states):
    dest.mkdir(parents=True, exist_ok=True)
    for item in states:
        sid = item["id"]
        body = RENDERERS[sid]()
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 320" width="640" height="320">\n'
            f'  <title>{item["alt"]}</title>\n'
            f'  {body}\n'
            f'</svg>\n'
        )
        (dest / f"{sid}.svg").write_text(svg)
