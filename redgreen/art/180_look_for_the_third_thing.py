"""Two things that move together may both be driven by a third one nobody drew."""
from redgreen.draw import *

TITLE = "Look for the third thing"
CAPTION = "Big feet, better reading: both come from being ten."
THEME = "thinking"
ALT = ("Two panels with the same shoe and open book. Left: a dashed red arrow from the shoe to the book, crossed "
       "out in red. Right: a solid green dot labelled age 10 above them, with a solid green arrow down to each.")

BASE = 720


def shoe(x):
    """A shoe seen from the side, heel at x, sole on BASE."""
    return poly([(x, BASE), (x + 180, BASE), (x + 186, BASE - 26), (x + 150, BASE - 54), (x + 96, BASE - 66),
                 (x + 66, BASE - 118), (x, BASE - 118)], W, MID, close=True) + line(x, BASE - 22, x + 184, BASE - 22, W, MID)


def book(cx):
    """An open book, spine at cx, resting on BASE."""
    b = ""
    for s in (-1, 1):
        b += poly([(cx, BASE), (cx + s * 92, BASE - 16), (cx + s * 92, BASE - 128), (cx, BASE - 112)], W, MID,
                  close=True)
        for k in range(3):
            y = BASE - 88 + k * 26
            b += line(cx + s * 20, y - 2, cx + s * 72, y - 8, DIM, HAIR)
    return b


def draw():
    # the trap: one causes the other
    b = shoe(92) + book(410)
    b += arrow(170, BASE - 150, 405, BASE - 160, R, MID, dash=True, bend=-80)
    b += cross(288, BASE - 275, 56)
    b += label(295, 800, "feet → reading?", R)
    # what works: a third thing drives both
    b += shoe(590) + book(890)
    top = (780, 330)
    b += dot(*top, 24, G)
    b += label(top[0], top[1] - 50, "age 10", G)
    b += arrow(top[0] - 16, top[1] + 30, 690, BASE - 140, G, MID)
    b += arrow(top[0] + 16, top[1] + 30, 880, BASE - 150, G, MID)
    return b
