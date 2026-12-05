"""Washing up between steps keeps the pile at three; leaving it for later builds thirty."""
from redgreen.draw import *

TITLE = "Clean as you cook"
CAPTION = "Wash three at a time and thirty never pile up."
THEME = "craft"
ALT = ("A chart of dirty dishes over the time of one meal. A dashed red staircase climbs to 30 by dinner. "
       "A solid green sawtooth rises to three and drops back to zero again and again.")


def draw():
    x0, x1, base, top = 140, 960, 780, 250
    y = lambda d: base - d * (base - top) / 30
    b = poly([(x0, 230), (x0, base), (x1 + 20, base)], MUTE, HAIR)
    b += label(160, 240, "dirty dishes", MUTE, anchor="start", bg=False)
    b += label(x1 + 20, 830, "dinner", MUTE, anchor="end", bg=False)
    # The trap: every pot waits in the sink.
    steps, pts = 10, [(x0, y(3))]
    for i in range(steps):
        xa, xb = x0 + (x1 - x0) * i / steps, x0 + (x1 - x0) * (i + 1) / steps
        pts += [(xa, y(3 * (i + 1))), (xb, y(3 * (i + 1)))]
    b += poly(pts, R, BOLD, dash=True)
    b += label(x1, y(30) - 30, "30 dishes", R, anchor="end")
    # What works: wash while it simmers.
    pts = [(x0, base)]
    for i in range(steps):
        xa, xb = x0 + (x1 - x0) * i / steps, x0 + (x1 - x0) * (i + 1) / steps
        pts += [(xb - 8, y(3)), (xb, base)]
    b += poly(pts, G, BOLD)
    b += label(x1, y(3) - 40, "never over 3", G, anchor="end")
    return b
