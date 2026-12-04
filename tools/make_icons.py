#!/usr/bin/env python3
"""App icons: the grumpy programmer's head and shoulders, straight from the game's own sprite.

SPRITE below is drawPixelChar() from index.html (facing right, standing, cane at rest), one entry
per fillRect. The icon is a close crop of it on the canvas background. It is pixel art, so every
size uses a whole number of pixels per sprite unit and nothing is ever smoothed.

usage: python tools/make_icons.py     (needs Pillow)
"""
import os

from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "icons")

BG = "#0d1117"  # the canvas background

# (colour, x, y, w, h) in sprite units, origin at the chin, in drawing order
SPRITE = [
    ("#c0c0c0", -10, -18, 20, 6), ("#c0c0c0", -12, -16, 4, 4), ("#c0c0c0", 8, -16, 4, 4),  # hair
    ("#ffd5b4", -8, -14, 16, 14),  # head
    ("#333333", -7, -10, 6, 5), ("#333333", 1, -10, 6, 5), ("#333333", -1, -9, 2, 3),  # glasses
    ("#aaddff", -6, -9, 4, 3), ("#aaddff", 2, -9, 4, 3),  # lenses
    ("#8b4513", -4, -3, 8, 2),  # grumpy mouth
    ("#c0392b", -10, 0, 20, 16),  # flannel shirt
    ("#e74c3c", -8, 2, 4, 4), ("#e74c3c", 0, 2, 4, 4), ("#e74c3c", -4, 8, 4, 4), ("#e74c3c", 4, 8, 4, 4),
    ("#2c3e50", -8, 16, 7, 10), ("#2c3e50", 1, 16, 7, 10),  # legs
    ("#1a1a1a", -9, 24, 8, 4), ("#1a1a1a", 1, 24, 8, 4),  # shoes
    ("#8b4513", 8, 2, 3, 26), ("#d2691e", 6, 0, 7, 4),  # cane, at rest
]
HAIR_TOP = -18


def bust(size, unit, top):
    """A size x size square: the sprite at `unit` pixels per sprite unit, hair starting `top` pixels
    down, centred, with whatever falls below the bottom edge cut off."""
    im = Image.new("RGB", (size, size), BG)
    d = ImageDraw.Draw(im)
    ox, oy = size // 2, top - HAIR_TOP * unit
    for colour, x, y, w, h in SPRITE:
        d.rectangle((ox + x * unit, oy + y * unit, ox + (x + w) * unit - 1, oy + (y + h) * unit - 1), fill=colour)
    return im


def rounded(im, radius):
    """The plain ("any") icon: a rounded tile, transparent outside."""
    size, big = im.size[0], im.size[0] * 4
    mask = Image.new("L", (big, big), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, big - 1, big - 1), radius=radius * 4, fill=255)
    out = im.convert("RGBA")
    out.putalpha(mask.resize((size, size), Image.LANCZOS))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    # iOS rounds the corners itself and shows transparency as black, so this one is full bleed
    bust(180, 6, 24).save(os.path.join(OUT, "apple-touch-icon.png"), optimize=True)
    # Android may crop a maskable icon to a circle 80% of its width, so the face sits inside that
    bust(512, 12, 136).save(os.path.join(OUT, "maskable-512.png"), optimize=True)
    rounded(bust(512, 16, 80), 112).save(os.path.join(OUT, "icon-512.png"), optimize=True)
    rounded(bust(192, 6, 30), 42).save(os.path.join(OUT, "icon-192.png"), optimize=True)
    rounded(bust(32, 1, 5), 7).save(os.path.join(OUT, "favicon-32.png"), optimize=True)
    print("icons written to icons/")


main()
