"""A migration left half done is worse than none: every search now covers two places."""
from redgreen.draw import *

TITLE = "Half migrated"
CAPTION = "A tool half the team adopted doubles where things live."
THEME = "work"
ALT = ("Left: documents split between two boxes, old tool and new tool, three each; a person below searches both along two dashed red "
       "arrows. Right: one box, one tool, holding all six documents and one solid green arrow from the person to it.")


def doc(x, y):
    return poly([(x, y), (x + 30, y), (x + 44, y + 14), (x + 44, y + 58), (x, y + 58)], W, HAIR, close=True)


def box(x, y, w, ndocs, step=62):
    b = rect(x, y, w, 170, W, MID)
    left = x + (w - (ndocs * step - 18)) / 2
    for i in range(ndocs):
        b += doc(left + i * step, y + 56)
    return b


def draw():
    # Left: two homes for the same kind of thing.
    b = box(100, 300, 190, 3) + box(330, 300, 190, 3)
    b += label(195, 268, "old tool", MUTE) + label(425, 268, "new tool", MUTE)
    b += fig(310, 780, "think", 200)
    b += arrow(285, 565, 200, 490, R, MID, dash=True, bend=10)
    b += arrow(335, 565, 420, 490, R, MID, dash=True, bend=-10)
    b += label(310, 835, "2 places to look", R)
    # Right: one home.
    b += line(CX + 30, 250, CX + 30, 820, DIM, HAIR)
    b += box(630, 300, 360, 6, step=56)
    b += label(810, 268, "one tool", MUTE)
    b += fig(810, 780, "stand", 200)
    b += arrow(810, 560, 810, 490, G, MID)
    b += label(810, 835, "1 place", G)
    return b
