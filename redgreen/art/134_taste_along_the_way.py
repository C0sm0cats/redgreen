"""Seasoning is a feedback loop: each taste is a chance to correct course."""
from redgreen.draw import *

TITLE = "Taste along the way"
CAPTION = "At minute sixty you can taste it, not fix it."
THEME = "craft"
ALT = ("Two 60-minute cooking timelines on white target lines. Top: a dashed red line drifts away and is tasted "
       "once, at minute 60, with a cross. Bottom: a solid green line is pulled back at each of five spoons, with a tick.")

L, RX = 130, 960


def at(minute):
    return L + (RX - L) * minute / 60


def spoon(x, y):
    """A spoon whose bowl is centred on (x, y), handle rising up and to the left."""
    bowl = (f"M{x} {y - 23} C{x + 22} {y - 23} {x + 22} {y + 23} {x} {y + 23} "
            f"C{x - 22} {y + 23} {x - 22} {y - 23} {x} {y - 23} Z")
    return path(bowl, W, HAIR, fill=W) + line(x - 6, y - 18, x - 46, y - 96, W, BOLD)


def draw():
    b = ""
    for y in (460, 720):
        b += line(L, y, RX, y, W, MID)
    b += label(RX, 830, "60 min", MUTE, anchor="end")
    # Red: one taste at the end, when it has drifted too far to fix.
    y = 460
    b += line(L, y, RX, y - 120, R, BOLD, dash=True)
    b += spoon(RX - 70, y - 160)
    b += cross(RX, y - 120, 52)
    b += label(L, y + 62, "1 taste · too salty", R, anchor="start")
    # Green: tasted every ten minutes, pulled back each time.
    y = 720
    pts = [(L, y)]
    for m in (10, 20, 30, 40, 50):
        pts += [(at(m) - 6, y - 30), (at(m) + 6, y)]
        b += spoon(at(m) + 30, y - 52)
    pts += [(RX, y)]
    b += poly(pts, G, BOLD)
    b += check(RX - 20, y - 70, 56)
    b += label(L, y + 58, "5 tastes · 5 fixes", G, anchor="start")
    return b
