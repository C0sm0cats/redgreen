"""A small recurring charge is judged by its monthly size, not by what it adds up to."""
from redgreen.draw import *

TITLE = "Small, monthly, forever"
CAPTION = "Nine a month is a thousand a decade. Each."
THEME = "money"
ALT = ("Six small white coins in a row, each under a tall column measured as ten years and 1,080. "
       "The three columns on the left are dashed red, labelled unused; the three on the right are solid green, labelled used.")

TW = 66
BASE = 726
XS = (128, 238, 348, 498, 608, 718)


TOP = BASE - 440


def tower(x, color, dash):
    """What one coin a month becomes: 120 coins, one block ten years tall."""
    return rect(x - TW / 2, TOP, TW, BASE - TOP, color, BOLD, dash)


def draw():
    b = ""
    for i, x in enumerate(XS):
        b += dot(x, 782, 20, W)
        b += tower(x, R, True) if i < 3 else tower(x, G, False)
    top = TOP
    b += label(XS[1], top - 34, "unused", R)
    b += label(XS[4], top - 34, "used", G)
    b += dim(805, top, 805, BASE)
    b += label(830, top + 22, "1,080", MUTE, anchor="start", size=28)
    b += label(830, (top + BASE) / 2 + 10, "10 years", MUTE, anchor="start", size=28)
    b += label(830, 795, "9 a month", MUTE, anchor="start", size=28)
    return b
