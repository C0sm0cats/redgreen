"""A short walk after a meal blunts the sugar spike that sitting lets through."""
from redgreen.draw import *

TITLE = "Walk after you eat"
CAPTION = "Fifteen minutes on foot flattens the sugar spike."
THEME = "health"
ALT = ("Blood sugar from a meal to two hours later. A tall dashed red peak has a seated figure beside it, "
       "labelled sat. A low solid green hump carries a walking figure, labelled walked 15 min.")

X0_, X1_, BASE = 130, 960, 760


def draw():
    b = poly([(X0_, 230), (X0_, BASE), (X1_, BASE)], MUTE, HAIR)
    b += label(X0_ + 20, 252, "sugar", MUTE, anchor="start", bg=False)
    b += label(X0_, BASE + 48, "meal", MUTE)
    b += label(X1_, BASE + 48, "2 h", MUTE, anchor="end")
    b += path(f"M{X0_} 680 C240 680 260 290 330 290 C400 290 420 640 560 670 S800 680 {X1_} 680", R, BOLD, dash=True)
    b += path(f"M{X0_} 680 C300 680 380 570 540 570 C700 570 760 680 {X1_} 680", G, BOLD)
    # The seated one, beside the spike.
    x, y = 470, 440
    seat = joints(x, y, "sit", 150)["hip"][1] + 6
    b += fig(x, y, "sit", 150) + line(x - 24, seat, x + 32, seat, W, MID)
    b += line(x - 24, seat, x - 24, y, W, MID) + line(x + 32, seat, x + 32, y, W, MID)
    b += line(x - 24, seat, x - 24, seat - 70, W, MID)
    b += label(x + 6, 282, "sat", R)
    # The walker, on top of the low hump.
    b += fig(700, 598, "walk", 150)
    b += label(710, 418, "walked 15 min", G)
    return b
