"""Opportunity cost: every choice quietly closes the options beside it."""
from redgreen.draw import *

TITLE = "Yes spends a no"
CAPTION = "Every yes is paid for with something you never saw."
THEME = "thinking"
ALT = ("Three doors side by side. A figure walks through the middle one, framed in solid green. The doors on either "
       "side are dashed red outlines, labelled not this and not that.")

FLOOR = 770
DW, DH = 200, 490
XS = (235, 540, 845)   # door centres


def door(cx, color, dash):
    x0 = cx - DW / 2
    b = poly([(x0, FLOOR), (x0, FLOOR - DH), (x0 + DW, FLOOR - DH), (x0 + DW, FLOOR)], color, BOLD if not dash else MID, dash)
    return b


def draw():
    b = line(X0 + 10, FLOOR, X1 - 10, FLOOR, W, MID)
    for cx in (XS[0], XS[2]):
        b += door(cx, R, True) + dot(cx + DW / 2 - 32, FLOOR - DH / 2, 9, R)
    b += door(XS[1], G, False)
    b += fig(XS[1] - 10, FLOOR, "walk", 250, W)
    b += label(XS[0], FLOOR + 60, "not this", R)
    b += label(XS[1], FLOOR + 60, "yes", G)
    b += label(XS[2], FLOOR + 60, "not that", R)
    return b
