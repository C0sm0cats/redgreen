"""Expertise is knowing what to ignore: the master looks at fewer things, not more."""
from redgreen.draw import *

TITLE = "Experts look at less"
CAPTION = "A novice checks twenty pieces; a master checks five."
THEME = "learning"
ALT = ("Two identical chess boards with twenty pieces each. Left: dashed red sight lines run from a person to every "
       "piece. Right: solid green sight lines run from a person to five pieces only.")

CELL = 42
PIECES = [(0, 1), (1, 0), (2, 2), (3, 0), (5, 1), (6, 0), (7, 2), (1, 3), (4, 3), (6, 4),
          (0, 5), (2, 5), (3, 4), (5, 5), (7, 5), (1, 6), (4, 6), (6, 7), (2, 7), (5, 3)]
KEY = {(4, 3), (5, 3), (3, 4), (6, 4), (5, 5)}


def board(x, y):
    b = rect(x, y, 8 * CELL, 8 * CELL, W, MID)
    for i in range(1, 8):
        b += line(x + i * CELL, y, x + i * CELL, y + 8 * CELL, DIM, HAIR)
        b += line(x, y + i * CELL, x + 8 * CELL, y + i * CELL, DIM, HAIR)
    return b


def side(x, color, keys_only):
    y = 230
    j = joints(x + 4 * CELL, 790, "stand", 190)
    hx, hy = j["head"]
    b = board(x, y)
    for c, r in PIECES:
        px, py = x + c * CELL + CELL / 2, y + r * CELL + CELL / 2
        if not keys_only or (c, r) in KEY:
            b += line(hx, hy - 25, px, py, color, HAIR, dash=color == R)
    for c, r in PIECES:
        px, py = x + c * CELL + CELL / 2, y + r * CELL + CELL / 2
        key = keys_only and (c, r) in KEY
        b += dot(px, py, 12, G if key else W)
    return b + fig(x + 4 * CELL, 790, "stand", 190)


def draw():
    b = side(100, R, False)
    b += label(268, 838, "20 looked at", R)
    b += side(644, G, True)
    b += label(812, 838, "5 looked at", G)
    return b
