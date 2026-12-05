"""In a meeting, nobody objecting tells you nothing about how many agree."""
from redgreen.draw import *

TITLE = "Silence is not a yes"
CAPTION = "Nobody objected is not everybody agreed."
THEME = "teams"
ALT = ("Five white figures stand in a row. Above the first, a solid green speech bubble holds a tick. "
       "Above the other four, empty dashed red speech bubbles holding only a faint ghost tick.")

XS = (170, 355, 540, 725, 910)
H = 250
GROUND = 770


def bubble(x, y, color, dash):
    """A speech bubble, tail pointing down to (x, y)."""
    w, h, top = 140, 100, y - 140
    left = x - w / 2
    outline = [(x - 16, top + h), (x - 8, y), (x + 26, top + h), (left + w, top + h), (left + w, top),
               (left, top), (left, top + h)]
    return poly(outline, color, MID, dash, close=True), (x, top + h / 2)


def draw():
    b = line(X0 + 3, GROUND, X1 - 3, GROUND, MUTE, HAIR)
    for i, x in enumerate(XS):
        b += fig(x, GROUND, "stand", H, W)
        top = joints(x, GROUND, "stand", H)["top"][1]
        yes = i == 0
        shape, (mx, my) = bubble(x + 10, top - 20, G if yes else R, not yes)
        b += shape
        b += check(mx, my + 4, 58, G, BOLD) if yes else check(mx, my + 4, 58, DIM, HAIR)
    b += label(XS[0], GROUND + 60, "1 yes", G)
    b += label((XS[1] + XS[4]) / 2, GROUND + 60, "4 assumed", R)
    return b
