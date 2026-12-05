"""A small annoyance fixed once beats the same annoyance felt a thousand times."""
from redgreen.draw import *

TITLE = "Oil the hinge"
CAPTION = "Two minutes of oil ends three years of wincing."
THEME = "life"
ALT = ("Two doors seen from the front. Left: dashed red squeak arcs pile up beside both hinges, labelled "
       "3 years of squeaks. Right: an oil can's long spout lets one solid green drop fall on the top hinge; a green tick.")

TOP, BOT, HINGES = 260, 760, (340, 680)


def door(x):
    """A door 220 wide, hinged on its left edge at x."""
    b = rect(x, TOP, 220, BOT - TOP, W, MID)
    for y in HINGES:
        b += rect(x - 12, y - 26, 24, 52, W, MID, fill=W)
    b += dot(x + 185, (TOP + BOT) / 2, 13, W)
    return b


def oil_can(x, y):
    """A cone-bodied oiler its long spout tip at (x, y)."""
    bx, by = x - 130, y + 200  # centre of the base
    body = [(bx - 66, by), (bx + 66, by), (bx + 20, by - 110), (bx - 20, by - 110)]
    return (poly(body, W, MID, close=True) + line(bx + 6, by - 110, x, y, W, MID)
            + line(bx - 14, by - 110, bx - 46, by - 140, W, MID))


def drop(x, y):
    """A solid teardrop, tip up at (x, y), 36 px tall."""
    d = f"M{x} {y} C{x + 16} {y + 18} {x + 16} {y + 36} {x} {y + 36} C{x - 16} {y + 36} {x - 16} {y + 18} {x} {y} Z"
    return path(d, G, HAIR, fill=G)


def draw():
    x = 260
    b = door(x)
    for y in HINGES:
        for r in (40, 75, 110):
            b += arc(x, y, r, 235, 305, R, MID, dash=True)
    b += label(x + 110, BOT + 60, "3 years of squeaks", R)
    x = 760
    b += door(x)
    b += oil_can(x - 22, HINGES[0] - 88)
    b += drop(x - 20, HINGES[0] - 70)
    b += check(x + 110, 430, 70)
    b += label(x + 110, BOT + 60, "2 min of oil", G)
    return b
