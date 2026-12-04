"""Closeness is built from many ordinary hours, not from rare big occasions."""
from redgreen.draw import *

TITLE = "Friendship is hours"
CAPTION = "Nobody gets close on a yearly catch-up."
THEME = "life"
ALT = ("Two pairs of figures facing each other. The first pair is joined by a thin dashed red line with "
       "three marks clumped in the middle. The second pair is joined by a solid green line built from 52 marks.")

H = 180
LEFT, RIGHT = 150, 930


def pair(feet):
    return fig(LEFT, feet, "stand", H) + fig(RIGHT, feet, "stand", H, flip=True)


def draw():
    b = ""
    # The trap: one evening a year.
    top = 460
    y = top - 0.58 * H
    b += pair(top)
    b += line(LEFT + 45, y, RIGHT - 45, y, R, MID, dash=True)
    for x in (CX - 18, CX, CX + 18):
        b += line(x, y - 26, x, y + 26, R, MID)
    b += label(CX, y + 92, "3 hours a year", R)
    # What works: an hour a week.
    bottom = 800
    y = bottom - 0.58 * H
    b += pair(bottom)
    x0, x1 = LEFT + 45, RIGHT - 45
    b += line(x0, y, x1, y, G, BOLD)
    for i in range(52):
        x = x0 + 8 + i * (x1 - x0 - 16) / 51
        b += line(x, y - 26, x, y + 26, G, MID)
    b += label(CX, y + 92, "52 hours a year", G)
    return b
