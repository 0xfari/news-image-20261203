#!/usr/bin/env python3
"""Render the 3 December 2026 front page: one 1024x1024 image, five stories.

All artwork is drawn with PIL primitives (rectangles, polygons, ellipses, lines).
No photos, no copied artwork, no text from any source image. Text is set with
DejaVu/Liberation fonts already on this machine.
"""
import glob
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 227)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
RED = (176, 32, 32)
CREAM = (246, 241, 227)
SKY = (183, 208, 228)
STEEL = (70, 90, 110)
SAND = (214, 186, 140)
TENT = (196, 164, 110)
WATER = (44, 110, 160)
GREEN = (46, 125, 50)


def find_font(bold=False, italic=False):
    """First matching system font; bold/italic preferred, regular as fallback."""
    pats = []
    if bold:
        pats += ["**/DejaVuSans-Bold.ttf", "**/LiberationSans-Bold.ttf", "**/NotoSans-Bold.ttf"]
    if italic:
        pats += ["**/DejaVuSans-Oblique.ttf", "**/LiberationSans-Italic.ttf"]
    pats += ["**/DejaVuSans.ttf", "**/LiberationSans-Regular.ttf", "**/NotoSans-Regular.ttf"]
    for pat in pats:
        hits = sorted(glob.glob("/usr/share/fonts/" + pat, recursive=True))
        if hits:
            return hits[0]
    raise RuntimeError("no usable TTF font found under /usr/share/fonts")


def font(size, bold=False, italic=False):
    return ImageFont.truetype(find_font(bold, italic), size)


def wrap(text, fnt, max_w):
    """Word-wrap `text` to lines no wider than max_w for font `fnt`."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, fnt, fill, leading=None):
    """Draw wrapped lines starting at (x, y); return y below the last line."""
    lh = leading or int(fnt.size * 1.22)
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def panel(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=INK, width=3)


def kicker_headline(d, x, y, max_w, kick, kick_fill, headline, head_size=26,
                    sub=None, sub_size=19):
    d.text((x, y), kick, font=font(head_size, bold=True), fill=kick_fill)
    y += head_size + 10
    y = text_block(d, x, y, wrap(headline, font(head_size, bold=True), max_w),
                   font(head_size, bold=True), INK)
    if sub:
        y += 6
        text_block(d, x, y, wrap(sub, font(sub_size), max_w), font(sub_size),
                   (80, 80, 80))
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- header ----------------------------------------------------------------
d.text((W // 2, 24), "THE WORLD IN ONE PAGE", font=font(28, bold=True),
       fill=NAVY, anchor="ma")
d.text((W // 2, 50), "3 DECEMBER 2026", font=font(58, bold=True),
       fill=INK, anchor="ma")
d.text((W // 2, 122), "THURSDAY  •  FIVE STORIES FROM AROUND THE WORLD",
       font=font(20), fill=(80, 80, 80), anchor="ma")
d.line([(24, 148), (1000, 148)], fill=RED, width=4)

# ---- lead panel: KYIV -------------------------------------------------------
panel(d, 24, 164, 1000, 452)
ix0, iy0, ix1, iy1 = 40, 180, 470, 436
d.rectangle([ix0, iy0, ix1, iy1], fill=SKY)
ground = iy1 - 24
d.rectangle([ix0, ground, ix1, iy1], fill=(120, 118, 105))
# skyline: dark blocks of varying height
blocks = [(40, 130), (108, 190), (176, 120), (244, 170), (312, 140), (380, 205)]
for bx, bh in blocks:
    d.rectangle([bx, ground - bh, bx + 62, ground], fill=NAVY)
    # windows: small cream dots
    for wy in range(ground - bh + 14, ground - 10, 26):
        for wx in (bx + 12, bx + 32):
            d.rectangle([wx, wy, wx + 8, wy + 10], fill=CREAM)
# damaged block: jagged crack down its face
d.line([(200, ground - 118), (214, ground - 92), (198, ground - 66),
        (212, ground - 40), (202, ground - 12)], fill=RED, width=5)
# smoke plume above the damaged block, inside the sky
for cx, cy, r in [(208, 235, 16), (224, 218, 20), (196, 216, 13), (218, 198, 15)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 150, 148))
# Ukrainian flag on the tallest block, inside the sky
d.line([(446, ground - 205), (446, ground - 227)], fill=INK, width=4)
d.rectangle([446, ground - 227, 486, ground - 215], fill=(0, 91, 187))
d.rectangle([446, ground - 215, 486, ground - 203], fill=(255, 213, 0))
kicker_headline(d, 500, 192, 468, "KYIV — UKRAINE", RED,
                "German embassy damaged as Russian strikes kill 24",
                head_size=36,
                sub="Strikes hit the capital overnight; the toll and the "
                    "embassy damage confirmed today.",
                sub_size=21)

# ---- row 2, left: GAZA ------------------------------------------------------
panel(d, 24, 468, 500, 712)
ix0, iy0, ix1, iy1 = 40, 484, 484, 586
d.rectangle([ix0, iy0, ix1, iy1], fill=(205, 222, 235))
# rain streaks
for rx in range(ix0 + 12, ix1 - 8, 34):
    d.line([(rx, iy0 + 6), (rx - 10, iy0 + 34)], fill=WATER, width=3)
# tents: A-frame triangles on sand
d.rectangle([ix0, iy1 - 34, ix1, iy1], fill=SAND)
for tx in (70, 190, 310):
    d.polygon([(tx, iy1 - 34), (tx + 42, iy1 - 92), (tx + 84, iy1 - 34)],
              fill=TENT, outline=INK)
    d.line([(tx + 42, iy1 - 92), (tx + 42, iy1 - 34)], fill=INK, width=2)
# flood water band with wave arcs
d.rectangle([ix0, iy1 - 16, ix1, iy1], fill=WATER)
for wx in range(ix0 + 8, ix1 - 20, 44):
    d.arc([wx, iy1 - 22, wx + 26, iy1 - 2], 180, 360, fill=(255, 255, 255), width=3)
kicker_headline(d, 40, 594, 444, "GAZA", WATER,
                "Storm floods 20,000 tents as winter bites",
                head_size=23,
                sub="Families in makeshift camps face rising water.",
                sub_size=16)

# ---- row 2, right: TÜRKIYE --------------------------------------------------
panel(d, 524, 468, 1000, 712)
cx0, cy0, cx1, cy1 = 540, 484, 984, 586
d.rectangle([cx0, cy0, cx1, cy1], fill=(255, 255, 255))
# axes
d.line([(cx0 + 14, cy1 - 14), (cx0 + 14, cy0 + 12)], fill=INK, width=3)
d.line([(cx0 + 14, cy1 - 14), (cx1 - 10, cy1 - 14)], fill=INK, width=3)
# rising inflation line
pts = [(560, 560), (620, 550), (680, 554), (740, 534), (800, 540),
       (860, 518), (920, 524), (962, 508)]
d.line(pts, fill=RED, width=4, joint="curve")
for px, py in pts:
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
# dashed 30% threshold line
for dx in range(cx0 + 20, cx1 - 14, 18):
    d.line([(dx, 538), (dx + 10, 538)], fill=GREEN, width=3)
d.text((cx1 - 52, 514), "30%", font=font(20, bold=True), fill=GREEN)
kicker_headline(d, 540, 594, 444, "TÜRKIYE", GREEN,
                "November inflation figures due today",
                head_size=23,
                sub="The 30% line is in focus as the data lands.",
                sub_size=16)

# ---- row 3, left: CHESS -----------------------------------------------------
panel(d, 24, 728, 500, 948)
bx0, by0 = 40, 756
sq = 20
for r in range(8):
    for c in range(8):
        fill = (255, 255, 255) if (r + c) % 2 == 0 else INK
        d.rectangle([bx0 + c * sq, by0 + r * sq,
                     bx0 + (c + 1) * sq, by0 + (r + 1) * sq], fill=fill)
d.rectangle([bx0, by0, bx0 + 8 * sq, by0 + 8 * sq], outline=INK, width=2)
# white king on e4 (light square), black queen on f6 (dark square):
# big crowned discs with thick contrasting outlines so they read at 300px
kx, ky = bx0 + 4 * sq + sq // 2, by0 + 4 * sq + sq // 2
d.ellipse([kx - 9, ky - 9, kx + 9, ky + 9], fill=CREAM, outline=INK, width=3)
d.line([(kx, ky - 14), (kx, ky + 14)], fill=INK, width=3)
d.line([(kx - 7, ky - 8), (kx + 7, ky - 8)], fill=INK, width=3)
qx, qy = bx0 + 5 * sq + sq // 2, by0 + 1 * sq + sq // 2
d.ellipse([qx - 9, qy - 9, qx + 9, qy + 9], fill=INK, outline=CREAM, width=3)
for dx in (-7, 0, 7):
    d.polygon([(qx + dx - 3, qy - 9), (qx + dx, qy - 16), (qx + dx + 3, qy - 9)],
              fill=INK)
kicker_headline(d, 216, 752, 268, "CHESS", INK,
                "Gukesh v Sindarov — Game 8 today",
                head_size=24,
                sub="World title match continues in the eighth game.",
                sub_size=18)

# ---- row 3, right: SUDAN ----------------------------------------------------
panel(d, 524, 728, 1000, 948)
dx0, dy0, dx1, dy1 = 540, 744, 700, 930
# torn document: two halves offset by a zigzag tear
d.polygon([(dx0, dy0), (dx0 + 70, dy0), (dx0 + 62, dy1 - 30), (dx0, dy1 - 30)],
          fill=(255, 255, 255), outline=INK)
d.polygon([(dx0 + 86, dy0), (dx1, dy0), (dx1, dy1 - 30), (dx0 + 78, dy1 - 30)],
          fill=(238, 238, 238), outline=INK)
for ly in (dy0 + 24, dy0 + 52, dy0 + 80):
    d.line([(dx0 + 12, ly), (dx0 + 58, ly)], fill=(150, 150, 150), width=3)
    d.line([(dx0 + 98, ly), (dx1 - 12, ly)], fill=(150, 150, 150), width=3)
# sand dunes at the foot of the document
d.arc([dx0 - 10, dy1 - 44, dx0 + 80, dy1 + 6], 180, 360, fill=SAND, width=4)
d.arc([dx0 + 60, dy1 - 36, dx1 + 10, dy1 + 6], 180, 360, fill=SAND, width=4)
kicker_headline(d, 716, 752, 268, "SUDAN", (150, 90, 20),
                "UAE quits Sudan peace talks",
                head_size=24,
                sub="Abu Dhabi cites \u201cno real commitment to peace\u201d.",
                sub_size=18)

# ---- footer -----------------------------------------------------------------
d.line([(24, 958), (1000, 958)], fill=INK, width=2)
d.text((W // 2, 976),
       "The world on Thursday 3 December 2026 — the five stories leading "
       "the morning editions.",
       font=font(19, italic=True), fill=(80, 80, 80), anchor="ma")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print("wrote", out, os.path.getsize(out), "bytes", img.size)
