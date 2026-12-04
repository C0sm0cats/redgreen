"""Trust accumulates in small deposits and is spent all at once."""
from redgreen.draw import *

TITLE = "Trust charges slowly"
CAPTION = "Months to fill, one afternoon to empty."
THEME = "teams"
ALT = ("A staircase of fourteen small solid green steps climbs from the bottom left to near the top right. "
       "From the top step a dashed red line drops straight back down to the baseline.")


def draw():
    base, x0, x1, top = 760, 110, 750, 290
    steps = 14
    sw, sh = (x1 - x0) / steps, (base - top) / steps
    pts = [(x0, base)]
    for i in range(steps):
        y = base - (i + 1) * sh
        pts += [(x0 + i * sw, y), (x0 + (i + 1) * sw, y)]
    b = line(X0 + 3, base, X1 - 3, base, MUTE, HAIR)
    b += poly(pts, G, BOLD)
    b += line(x1, top, x1, base - 6, R, BOLD, dash=True)
    b += dim(x0, 815, x1, 815)
    b += label((x0 + x1) / 2, 829, "14 months", MUTE)
    b += label(250, 540, "earned", G)
    b += label(x1 + 26, 540, "1 afternoon", R, anchor="start")
    return b
