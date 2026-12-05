"""'More' is a goalpost that retreats; 'enough' only exists if you set it yourself."""
from redgreen.draw import *

TITLE = "Enough is a flag you plant"
CAPTION = "The flag marked MORE moves each time you arrive."
THEME = "life"
ALT = ("A figure plants a solid green flag labelled enough in the ground beside them. "
       "Ahead, three dashed red flags, the nearest labelled more, shrink into the distance.")


def draw():
    ground = 760
    b = line(X0 + 5, ground, X1 - 5, ground, W, MID)
    b += fig(200, ground, "point", 250, W)
    b += flag(283, ground, 380, G)
    b += label(300, 342, "enough", G, anchor="start")
    for x, h in ((560, 300), (750, 220), (905, 160)):
        b += flag(x, ground, h, R, dash=True)
    b += label(575, ground - 300 - 34, "more", R, anchor="start")
    return b
