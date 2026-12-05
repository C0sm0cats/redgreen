"""Stored things occupy floor you pay for by the square metre."""
from redgreen.draw import *

TITLE = "Things charge rent"
CAPTION = "You pay the rent. The unopened boxes live there."
THEME = "life"
ALT = ("Two identical rooms. Left: half the floor is stacked with dashed red boxes labelled 6 m² of boxes, "
       "a figure squeezed beside them. Right: the same room with a clear floor and a solid green figure stretching.")

FLOOR, TOP, W_ = 780, 300, 400


def room(x):
    return poly([(x, TOP), (x, FLOOR), (x + W_, FLOOR), (x + W_, TOP)], W, MID) + line(x - 10, TOP, x + W_ + 10, TOP, W, MID)


def draw():
    b = room(100) + room(580)
    # Left: boxes take half the floor.
    for col, (bx, rows) in enumerate(((290, 3), (390, 2))):
        for r in range(rows):
            b += rect(bx + 8, FLOOR - (r + 1) * 92 + 6, 84, 80, R, MID, dash=True)
    b += label(300, FLOOR + 50, "6 m² of boxes", R)
    b += fig(175, FLOOR, "slump", 200)
    # Right: the same room, clear.
    b += fig(780, FLOOR, "stretch", 220, G)
    b += label(780, FLOOR + 50, "6 m² back", G)
    return b
