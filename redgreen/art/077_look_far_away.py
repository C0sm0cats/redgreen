"""Eyes locked at arm's length all day need regular breaks at a distance."""
from redgreen.draw import *

TITLE = "Look far away"
CAPTION = "Eyes built for the horizon spend the day at 50 cm."
THEME = "health"
ALT = ("A figure sits at a desk. A short dashed red sight line runs from the eye to a screen an arm away. "
       "A long solid green sight line rises over the screen, through a window, to a tree on the horizon.")

FLOOR = 800
FX, H = 170, 240


def draw():
    b = line(X0 + 10, FLOOR, X1 - 10, FLOOR, W, MID)
    # chair and person
    seat = FLOOR - 0.29 * H + 8
    b += poly([(FX - 38, seat - 120), (FX - 38, FLOOR)], W, MID)
    b += poly([(FX - 38, seat), (FX + 34, seat), (FX + 34, FLOOR)], W, MID)
    b += fig(FX, FLOOR, "sit", H, W)
    ex, ey = joints(FX, FLOOR, "sit", H)["head"]
    ex += 28
    # desk and screen, an arm away
    desk = 680
    b += line(260, desk, 480, desk, W, MID) + line(460, desk, 460, FLOOR, W, MID)
    sx = 400
    b += rect(sx, ey - 48, 14, 96, W, MID, fill=W) + line(sx + 7, ey + 48, sx + 7, desk, W, MID)
    b += line(sx - 20, desk, sx + 34, desk, W, MID)
    # the window, the horizon and a far tree
    wx0, wy0, wx1, wy1 = 600, 230, 985, 580
    b += rect(wx0, wy0, wx1 - wx0, wy1 - wy0, W, MID)
    hz = 380
    b += line(wx0 + 4, hz, wx1 - 4, hz, MUTE, HAIR)
    tx = 905
    b += line(tx, hz, tx, hz - 26, W, MID)
    b += poly([(tx - 34, hz - 26), (tx, hz - 110), (tx + 34, hz - 26)], W, MID, close=True, fill=W)
    # sight lines
    b += line(ex, ey, sx - 18, ey, R, BOLD, dash=True)
    b += line(ex, ey - 8, tx - 40, hz - 60, G, BOLD)
    b += label(sx + 40, ey + 11, "50 cm", R, anchor="start")
    b += label(tx - 60, hz + 60, "20 m", G, anchor="end")
    return b
