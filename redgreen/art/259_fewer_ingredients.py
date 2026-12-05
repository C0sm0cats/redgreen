"""Each added ingredient dilutes the others; a few given room can each be tasted."""
from redgreen.draw import *

TITLE = "Fewer ingredients"
CAPTION = "Twelve ingredients compete. Four can each be tasted."
THEME = "creativity"
ALT = ("Two white plates. Left: twelve small dashed red blobs crowded against each other. "
       "Right: four large solid green shapes, a circle, square, triangle and diamond, with space between them.")

C1, C2, CY_ = (300, 500), (780, 500), 500


def plate(cx, cy):
    return circle(cx, cy, 205, W, MID) + circle(cx, cy, 165, DIM, HAIR)


def draw():
    b = plate(*C1) + plate(*C2)
    cx, cy = C1
    pts = [(-75, -80), (0, -95), (75, -80), (-110, -10), (-38, -20), (38, -15), (110, -5),
           (-80, 65), (-5, 55), (70, 70), (-35, 120), (35, 125)]
    for i, (dx, dy) in enumerate(pts):
        b += circle(cx + dx, cy + dy, 32 + (i % 3) * 4, R, MID, dash=True)
    b += label(cx, 790, "12 ingredients", R)
    cx, cy = C2
    s = 42
    b += circle(cx - 75, cy - 75, s, G, MID, fill=G)
    b += rect(cx + 75 - s, cy - 75 - s, 2 * s, 2 * s, G, MID, fill=G)
    b += poly([(cx - 75, cy + 75 - s - 4), (cx - 75 + s + 4, cy + 75 + s), (cx - 75 - s - 4, cy + 75 + s)], G, MID, close=True, fill=G)
    b += poly([(cx + 75, cy + 75 - s - 8), (cx + 75 + s + 8, cy + 75), (cx + 75, cy + 75 + s + 8), (cx + 75 - s - 8, cy + 75)], G, MID, close=True, fill=G)
    b += label(cx, 790, "4 ingredients", G)
    return b
