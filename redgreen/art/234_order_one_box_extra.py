"""Tiles, paint and yarn vary between production batches; buying the spare up front keeps the shade."""
from redgreen.draw import *

TITLE = "Order one box extra"
CAPTION = "Tiles from a later batch are never quite the same shade."
THEME = "craft"
ALT = ("Two tiled floors of white tile outlines. Top: the last five tiles are grey, outlined in dashed red, from a second batch, "
       "beside a grey ghost box. Bottom: every tile matches, and a solid green spare box stands beside the floor with a tick.")

T, STEP, COLS, ROWS = 76, 84, 8, 3
LEFT = 100


def floor(y, odd=0):
    b = ""
    for i in range(COLS * ROWS):
        x, ty = LEFT + (i % COLS) * STEP, y + (i // COLS) * STEP
        if i >= COLS * ROWS - odd:
            b += rect(x, ty, T, T, R, MID, dash=True, fill=MUTE)
        else:
            b += rect(x, ty, T, T, W, MID)
    return b


def box(x, base, color, w, fill=None):
    b = rect(x, base - 120, 150, 120, color, w, fill=fill)
    return b + poly([(x, base - 120), (x + 30, base - 150), (x + 120, base - 150), (x + 150, base - 120)], color, w)


def draw():
    y = 230
    b = floor(y, odd=5)
    b += box(840, y + 3 * STEP - 8, DIM, HAIR)
    b += label(LEFT + COLS * STEP - 8, y + 3 * STEP + 44, "batch 2 · off shade", R, anchor="end")
    y = 545
    b += floor(y)
    b += box(840, y + 3 * STEP - 8, G, MID, fill=G)
    b += check(915, y + 50, 50, G, BOLD)
    b += label(990, y + 3 * STEP + 44, "+1 box, same batch", G, anchor="end")
    return b
