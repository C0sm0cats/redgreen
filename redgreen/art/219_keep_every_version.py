"""Saving over the same file throws away the earlier versions, including the best one."""
from redgreen.draw import *

TITLE = "Keep every version"
CAPTION = "The draft you liked best was saved over on Tuesday."
THEME = "creativity"
ALT = ("Two rows of six document positions. Top: five grey ghost documents and one white file; the third ghost, "
       "the best draft, is a dashed red outline with a red cross. Bottom: six white documents, the third solid green with a tick.")

DW, DH, FOLD = 110, 150, 30
XS = [100 + i * 152 for i in range(6)]


def doc(x, y, color=W, w=MID, dash=False, fill=None, lines=True):
    b = poly([(x, y), (x + DW - FOLD, y), (x + DW, y + FOLD), (x + DW, y + DH), (x, y + DH)],
             color, w, dash, close=True, fill=fill)
    if lines:
        ink = BG if fill else color
        for k in range(3):
            b += line(x + 20, y + 58 + k * 28, x + DW - 20 - (24 if k == 2 else 0), y + 58 + k * 28, ink, HAIR)
    return b


def draw():
    # Top: one file, saved over five times.
    y = 260
    b = ""
    for i, x in enumerate(XS):
        if i == 5:
            b += doc(x, y)
        elif i == 2:
            b += doc(x, y, R, BOLD, dash=True, lines=False)
            b += cross(x + DW / 2, y + DH / 2 + 10, 50, R, BOLD)
        else:
            b += doc(x, y, DIM, HAIR, lines=False)
    b += label(XS[2] + DW / 2, y + DH + 56, "v3, saved over", R)
    # Bottom: every version kept.
    y = 590
    for i, x in enumerate(XS):
        b += doc(x, y, G, MID, fill=G) if i == 2 else doc(x, y)
    b += check(XS[2] + DW / 2, y - 40, 50, G, BOLD)
    b += label(XS[2] + DW / 2, y + DH + 56, "v3, still there", G)
    return b
