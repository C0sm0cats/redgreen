"""Practice sorted by type lets the hand copy the method; mixed practice makes the head choose it."""
from redgreen.draw import *

TITLE = "Mix the problems"
CAPTION = "Four of a kind in a row: the last three are copies."
THEME = "learning"
ALT = ("Two worksheets of twelve cells. Left: a column of triangles, a column of circles, a column of squares, "
       "a dashed red arrow running down each column. Right: the same shapes shuffled, each cell with a green tick.")

CW, CH = 130, 135


def shape(kind, x, y, color=W):
    if kind == 0:
        return poly([(x, y - 30), (x + 32, y + 26), (x - 32, y + 26)], color, MID, close=True)
    if kind == 1:
        return circle(x, y, 30, color, MID)
    return rect(x - 28, y - 28, 56, 56, color, MID)


def sheet(left, top, kinds):
    b = rect(left, top, 3 * CW, 4 * CH, W, MID)
    for c in range(1, 3):
        b += line(left + c * CW, top, left + c * CW, top + 4 * CH, MUTE, HAIR)
    for r in range(1, 4):
        b += line(left, top + r * CH, left + 3 * CW, top + r * CH, MUTE, HAIR)
    return b


def draw():
    top = 230
    b = sheet(100, top, None)
    for c in range(3):
        for r in range(4):
            b += shape(c, 100 + c * CW + 46, top + r * CH + CH / 2)
        b += arrow(100 + c * CW + 104, top + 40, 100 + c * CW + 104, top + 4 * CH - 30, R, MID, dash=True)
    b += label(295, 826, "sorted by type", R)
    mixed = [0, 2, 1, 1, 0, 2, 2, 1, 0, 0, 2, 1]
    left = 590
    b += sheet(left, top, None)
    for i, k in enumerate(mixed):
        c, r = i % 3, i // 3
        x, y = left + c * CW + 46, top + r * CH + CH / 2
        b += shape(k, x, y)
        b += check(x + 58, y + 26, 30, G, MID)
    b += label(left + 195, 826, "mixed", G)
    return b
