"""Sunk cost: what is already spent is the same on every option, so it cannot decide between them."""
from redgreen.draw import *

TITLE = "Already paid"
CAPTION = "Choose by what is left, not by what is spent."
THEME = "thinking"
ALT = ("A walker at a fork, 5 km of grey road behind them. The old road continues as a long dashed red detour, "
       "14 km to the flag. A straight solid green line reaches the same flag in 7 km.")


def draw():
    y = 590
    b = line(90, y, 440, y, MUTE, BOLD)
    b += path(f"M470 {y} L600 {y} C740 {y} 690 790 830 790 C960 790 990 650 962 520 C948 450 930 400 905 352",
              R, BOLD, dash=True)
    b += line(470, y, 893, 352, G, BOLD)
    b += flag(900, 345, 130, W)
    b += fig(455, y, "walk", 165, W)
    b += label(90, y - 36, "5 km behind", MUTE, anchor="start")
    b += label(660, 385, "7 km if you switch", G, anchor="end")
    b += label(500, 760, "14 km if you stay", R)
    return b
