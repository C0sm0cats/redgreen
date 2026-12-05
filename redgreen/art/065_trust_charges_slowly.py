"""Trust accumulates in small deposits and is spent all at once."""
from redgreen.draw import *

TITLE = "Trust charges slowly"
CAPTION = "One broken promise sends the count back to zero."
THEME = "teams"
ALT = ("Two batteries. Top: fourteen solid green cells fill it, labelled 14 kept. "
       "Bottom: the same battery drained: one dashed red outline where the cells were, labelled 1 broken, 0 left.")


def battery(y):
    """A battery outline, top-left corner at (110, y)."""
    return rect(110, y, 760, 190, W, MID, r=18) + rect(870, y + 60, 36, 70, W, MID, fill=W, r=6)


def draw():
    # Charged one kept promise at a time.
    b = battery(250)
    for i in range(14):
        b += rect(132 + i * 52, 272, 40, 146, G, MID, fill=G)
    b += label(110, 490, "14 kept", G, anchor="start")
    # One broken promise later: empty.
    b += battery(560)
    b += rect(132, 582, 716, 146, R, MID, dash=True)
    b += label(110, 800, "1 broken · 0 left", R, anchor="start")
    return b
