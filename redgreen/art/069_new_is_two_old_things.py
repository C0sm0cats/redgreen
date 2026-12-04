"""Invention is mostly combination: two known things, brought close enough to overlap."""
from redgreen.draw import *

TITLE = "New is two old things"
CAPTION = "Most inventions are introductions."
THEME = "creativity"
ALT = ("A small white circle and a small white square, far apart, each with an arrow to a large circle and "
       "square that overlap, the shared quarter filled solid green. Aside, an empty dashed red frame with a cross.")


def draw():
    # Two old things.
    b = circle(160, 340, 58, W, MID)
    b += rect(102, 612, 116, 116, W, MID)
    b += label(160, 452, "old", MUTE) + label(160, 790, "old", MUTE)
    # Brought together: the overlap is the new thing.
    sq, side, r = (325, 430), 225, 150
    cx, cy = sq[0] + side, sq[1]  # the circle is centred on the square's top-right corner
    b += path(f"M{cx} {cy} L{cx - r} {cy} A{r} {r} 0 0 0 {cx} {cy + r} Z", G, MID, fill=G)
    b += rect(sq[0], sq[1], side, side, W, MID)
    b += circle(cx, cy, r, W, MID)
    b += arrow(230, 350, 300, 410, W, MID, bend=-8)
    b += arrow(230, 670, 300, 615, W, MID, bend=8)
    b += label(cx - r / 2, 712, "new", G)
    # The trap: waiting for something to come from nothing.
    b += line(740, 250, 740, 800, DIM, HAIR)
    b += rect(805, 380, 150, 190, R, MID, dash=True)
    b += cross(880, 475, 44, R, MID)
    b += label(880, 640, "from nothing", R)
    return b
