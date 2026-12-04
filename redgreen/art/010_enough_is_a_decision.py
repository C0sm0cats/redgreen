"""'More' is a goalpost that retreats; 'enough' only exists if you set it yourself."""
from redgreen.draw import *

TITLE = "Enough is a decision"
CAPTION = "The flag marked MORE moves each time you arrive."
THEME = "life"
ALT = ("A figure plants a solid green flag labelled enough in the ground beside them. "
       "Ahead, three dashed red flags labelled more shrink into the distance.")


def draw():
    ground = 760
    b = line(X0 + 5, ground, X1 - 5, ground, W, MID)
    b += fig(200, ground, "point", 250, W)
    b += flag(283, ground, 420, G)
    b += label(300, 302, "enough", G, anchor="start")
    for x, h in ((600, 260), (790, 190), (915, 135)):
        b += flag(x, ground, h, R, dash=True)
        b += label(x + 6, ground - h - 34, "more", R)
    return b
