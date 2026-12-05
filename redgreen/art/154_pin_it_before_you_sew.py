"""A minute of setup holds the work still while you do the part that is hard to undo."""
from redgreen.draw import *

TITLE = "Pin it before you sew"
CAPTION = "A minute of pins saves an hour with the seam ripper."
THEME = "craft"
ALT = ("Two strips of fabric with their edge at the bottom. Top: a dashed red stitch line that starts straight, "
       "drifts and runs off the edge. Bottom: ten pins across the edge and a straight solid green seam beside it.")

L, RT = 95, 985


def fabric(top, bottom):
    return rect(L, top, RT - L, bottom - top, W, MID)


def draw():
    # The trap: sewn freehand.
    top, edge = 235, 400
    b = fabric(top, edge)
    b += path(f"M{L + 40} {edge - 45} C{L + 360} {edge - 45} {L + 620} {edge - 30} {RT - 70} {edge + 30}", R, BOLD, True)
    b += label(RT, edge + 78, "0 pins", R, anchor="end")
    # What works: pinned first.
    top, edge = 535, 700
    b += fabric(top, edge)
    for i in range(10):
        x = L + 60 + i * 86
        b += line(x, top + 55, x, edge + 26, W, MID) + dot(x, top + 55, 12, W)
    b += line(L + 40, edge - 45, RT - 40, edge - 45, G, BOLD)
    b += label(RT, edge + 90, "10 pins", G, anchor="end")
    return b
