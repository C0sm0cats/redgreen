"""Work in progress has no value until it ships; spreading effort thin delays everything."""
from redgreen.draw import *

TITLE = "Stop starting"
CAPTION = "Five things at 20% ship exactly nothing."
THEME = "work"
ALT = ("Two stacks of five progress bars. Top: every bar is one fifth full in dashed red. Bottom: the same "
       "effort as one bar completely full in solid green with a tick, and four empty bars waiting.")

X, LEN, H, GAP = 90, 620, 36, 58


def track(y):
    return rect(X, y, LEN, H, DIM, HAIR, r=6)


def draw():
    b = ""
    top, bottom = 212, 556
    for i in range(5):
        y = top + i * GAP
        b += track(y) + rect(X, y, LEN / 5, H, R, MID, dash=True, r=6)
    for i in range(5):
        y = bottom + i * GAP
        b += track(y)
    b += rect(X, bottom, LEN, H, G, MID, fill=G, r=6)
    b += check(X + LEN + 64, bottom + H / 2 - 4, 56, G, BOLD)
    b += label(990, top + 2 * GAP + 6, "5 started", R, anchor="end")
    b += label(990, top + 2 * GAP + 56, "0 shipped", MUTE, anchor="end")
    b += label(990, bottom + 2 * GAP + 6, "1 shipped", G, anchor="end")
    b += label(990, bottom + 2 * GAP + 56, "4 waiting", MUTE, anchor="end")
    return b
