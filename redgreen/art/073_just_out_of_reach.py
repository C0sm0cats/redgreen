"""We learn fastest at the edge of what we can already do."""
from redgreen.draw import *

TITLE = "Just out of reach"
CAPTION = "Too easy teaches nothing. Too hard teaches quitting."
THEME = "learning"
ALT = ("A figure stands reaching up beside three shelves, each holding a box. A dashed red shelf at hip height, "
       "labelled too easy. A dashed red shelf far overhead, labelled too hard. A solid green shelf just above "
       "the fingertips.")

GROUND = 820
FX, H = 300, 250
X_SHELF = (345, 760)
BOX = 84


def shelf(y, color, dash):
    """A shelf at height y with a box resting on it, above the figure's hand."""
    x0, x1 = X_SHELF
    b = line(x0, y, x1, y, color, BOLD, dash)
    return b + rect(x0 + 70, y - 6 - BOX, BOX, BOX, W, MID, r=4)


def draw():
    j = joints(FX, GROUND, "reach", H)
    hand_y = j["hand_front"][1]
    b = line(X0 + 10, GROUND, X1 - 10, GROUND, W, MID)
    b += fig(FX, GROUND, "reach", H, W)
    low, good, high = GROUND - 0.44 * H, hand_y - 50, 300
    b += shelf(low, R, True) + shelf(good, G, False) + shelf(high, R, True)
    b += label(800, low + 11, "too easy", R, anchor="start")
    b += label(800, good + 11, "stretch", G, anchor="start")
    b += label(800, high + 11, "too hard", R, anchor="start")
    return b
