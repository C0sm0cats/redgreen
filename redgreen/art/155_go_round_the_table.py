"""Volume is not quality; a round gives every idea the same airtime."""
from redgreen.draw import *

TITLE = "Go round the table"
CAPTION = "One loud voice sounds like the whole table."
THEME = "teams"
ALT = ("Two tables of six seen from above. Left: one person's huge dashed red speech bubble fills the space above "
       "the table. Right: six small solid green speech bubbles, one per "
       "seat, and a tick.")

CY = 545


def table(cx):
    b = rect(cx - 135, CY - 60, 270, 120, W, MID, r=16)
    for dx in (-90, 0, 90):
        b += dot(cx + dx, CY - 98, 22, W) + dot(cx + dx, CY + 98, 22, W)
    return b


def bubble(x, y, w, h, color, dash=False, fill=None, tail_up=False, tx=None, tail=1.0, r=None):
    """Speech bubble centred on (x, y); its tail points down (or up) to the speaker."""
    b = rect(x - w / 2, y - h / 2, w, h, color, MID, dash, fill=fill, r=min(h / 2, 30) if r is None else r)
    t = -1 if tail_up else 1
    ty = y + t * h / 2
    tx = x if tx is None else tx
    b += poly([(tx - 16 * tail, ty), (tx, ty + t * 26 * tail), (tx + 16 * tail, ty)], color, MID, dash, fill=fill)
    return b


def draw():
    # The trap: one voice fills the room.
    lx = 300
    b = table(lx)
    b += bubble(lx + 10, 290, 410, 160, R, True, tx=lx - 90, tail=1.6)
    b += label(lx, 815, "1 of 6 heard", R)
    # What works: a round, one turn each.
    rx = 760
    b += table(rx)
    seats = [(-90, -1), (0, -1), (90, -1), (90, 1), (0, 1), (-90, 1)]  # clockwise from top-left
    for dx, side in seats:
        x, y = rx + dx, CY + side * 98 + side * 84
        b += bubble(x, y, 78, 52, G, tail_up=side > 0, r=12)
    b += check(rx + 175, CY + 176, 48)
    b += label(rx, 815, "6 of 6 heard", G)
    return b
