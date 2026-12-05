"""A fast rollback turns a bad deploy into a blip; without one, every fix is written under fire."""
from redgreen.draw import *

TITLE = "Undo in five minutes"
CAPTION = "A deploy you cannot roll back is fixed forward, slowly."
THEME = "engineering"
ALT = ("Two incident timelines starting at a deploy. Top: a long dashed red outage bar labelled fix forward, 3 h. "
       "Bottom: a short solid green bar labelled rollback, 5 min, then a white line back to normal with a tick.")

X_DEP, X_END = 160, 960


def draw():
    b = ""
    per_min = (X_END - X_DEP) / 180
    for y in (420, 680):
        b += line(X_DEP, y - 90, X_DEP, y + 50, W, MID)
        b += label(X_DEP, y - 115, "deploy", MUTE)
    # Red: three hours down.
    yr = 420
    b += rect(X_DEP + 10, yr - 40, X_END - X_DEP - 10, 80, R, BOLD, dash=True)
    b += label((X_DEP + X_END) / 2, yr + 100, "fix forward · 3 h", R)
    # Green: five minutes, then normal.
    yg = 680
    gw = max(5 * per_min, 40)
    b += rect(X_DEP + 10, yg - 40, gw, 80, G, MID, fill=G)
    b += line(X_DEP + 10 + gw + 20, yg, X_END - 70, yg, W, MID)
    b += check(X_END - 25, yg, 50, G, BOLD)
    b += label(X_DEP, yg + 100, "rollback · 5 min", G, anchor="start")
    return b
