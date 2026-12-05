"""A small recurring charge is judged by its monthly size, not by what it adds up to."""
from redgreen.draw import *

TITLE = "Small, monthly, forever"
CAPTION = "Nine a month is a thousand a decade. Each."
THEME = "money"
ALT = ("Six small white coins in a row, each under a tower of ten stacked year blocks measured as ten years and 1,080. "
       "The three on the left are empty dashed red columns, labelled 3 unused, 3,240; the three on the right are solid green, labelled 3 used.")

TW = 66
BASE = 726
XS = (128, 238, 348, 498, 608, 718)


TOP = BASE - 440


def tower(x, used):
    """What one coin a month becomes: ten stacked years. Solid blocks if it bought something, one hollow column if not."""
    if not used:
        return rect(x - TW / 2, BASE - 436, TW, 436, R, BOLD, dash=True)
    return "".join(rect(x - TW / 2, BASE - 36 - k * 44, TW, 36, G, MID, fill=G) for k in range(10))


def draw():
    b = ""
    for i, x in enumerate(XS):
        b += dot(x, 782, 20, W)
        b += tower(x, i >= 3)
    top = TOP
    b += label(XS[1], top - 34, "3 unused · 3,240", R)
    b += label(XS[4], top - 34, "3 used", G)
    b += dim(805, top, 805, BASE)
    b += label(830, top + 22, "1,080", MUTE, anchor="start", size=28)
    b += label(830, (top + BASE) / 2 + 10, "10 years", MUTE, anchor="start", size=28)
    b += label(830, 795, "9 a month", MUTE, anchor="start", size=28)
    return b
