"""A discount is not income: buying at half price still costs half the price."""
from redgreen.draw import *

TITLE = "Half off is not free"
CAPTION = "You did not save fifty. You spent fifty."
THEME = "money"
ALT = ("A price tag with 100 struck through and 50 below. Beside it, a bar for buying: a solid white block, "
       "spent 50, under a dashed red empty block, saved 50. Grey headers read bought and left it. A second bar for not buying: a solid green block, kept 100.")

BASE, U = 770, 4.3   # px per unit of money


def tag(x, y):
    w, h = 240, 300
    pts = [(x, y + 60), (x + w / 2, y), (x + w, y + 60), (x + w, y + h), (x, y + h)]
    b = poly(pts, W, MID, close=True) + circle(x + w / 2, y + 52, 14, W, MID)
    return b


def draw():
    # The tag.
    tx, ty = 100, 470
    b = tag(tx, ty)
    b += label(tx + 120, ty + 160, "100", MUTE, size=44, bg=False)
    b += line(tx + 70, ty + 146, tx + 170, ty + 132, W, MID)
    b += label(tx + 120, ty + 250, "50", W, size=64, bg=False)
    # Bought: the white half is real, the red half is a story.
    bx, w = 460, 200
    b += rect(bx, BASE - 50 * U, w, 50 * U, W, MID, fill=W)
    b += rect(bx, BASE - 100 * U, w, 50 * U, R, MID, dash=True)
    b += label(bx + w / 2, BASE - 75 * U + 12, "saved 50", R)
    b += label(bx + w / 2, BASE + 50, "spent 50", W)
    b += label(bx + w / 2, 280, "bought", MUTE)
    # Not bought: all of it is still there.
    gx = 760
    b += rect(gx, BASE - 100 * U, w, 100 * U, G, MID, fill=G)
    b += label(gx + w / 2, BASE + 50, "kept 100", G)
    b += label(gx + w / 2, 280, "left it", MUTE)
    return b
