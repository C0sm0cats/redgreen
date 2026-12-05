"""The same question gets more expensive every day you do not ask it."""
from redgreen.draw import *

TITLE = "Ask in minute one"
CAPTION = "Thirty seconds now, or three days redone in week six."
THEME = "learning"
ALT = ("A timeline with a row of cost bars that grow from left to right. At minute one, a green question mark "
       "over a tiny green bar. At week six, a red question mark over a towering dashed red bar.")

BASE = 760
BW = 64


def qmark(x, top, s, color, dash=False):
    """A question mark `s` px tall, top centre at (x, top)."""
    r = 0.26 * s
    cy = top + r
    hook = arc(x, cy, r, -80, 165, color, BOLD, dash)
    ex, ey = x + r * 0.26, cy + r * 0.97
    stem = poly([(ex, ey), (x, ey + 0.08 * s), (x, top + 0.74 * s)], color, BOLD, dash)
    return hook + stem + dot(x, top + 0.95 * s, 10, color)


def draw():
    b = line(X0 + 3, BASE, X1 - 3, BASE, MUTE, HAIR)
    # What the same question costs as the weeks go by.
    xs = (170, 290, 410, 530, 650, 770)
    hs = (12, 20, 34, 58, 100, 170)
    for x, h in zip(xs[1:], hs[1:]):
        b += rect(x - BW / 2, BASE - h, BW, h, DIM, HAIR, fill=DIM)
    b += rect(xs[0] - BW / 2, BASE - hs[0], BW, hs[0], G, HAIR, fill=G)
    b += qmark(xs[0], BASE - hs[0] - 240, 200, G)
    big = 890
    b += rect(big - BW / 2, 450, BW, BASE - 450 - 4, R, MID, dash=True)
    b += qmark(big, 216, 200, R)
    b += label(xs[0], 812, "minute 1", MUTE)
    b += label(big, 812, "week 6", MUTE)
    b += label(xs[0] - 44, 468, "30 seconds", G, anchor="start")
    b += label(big - 58, 482, "3 days redone", R, anchor="end")
    return b
