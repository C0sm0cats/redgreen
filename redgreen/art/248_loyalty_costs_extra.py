"""Auto-renewed contracts creep up every year; asking for a new quote resets the price."""
from redgreen.draw import *

TITLE = "Loyalty costs extra"
CAPTION = "The renewal price counts on nobody checking."
THEME = "money"
ALT = ("A price-over-five-years chart. A dashed red staircase climbs one step every year, labelled auto-renewed. "
       "A solid green line jumps up at each renewal and drops straight back, labelled requoted yearly. "
       "A grey dimension line marks the gap.")

BASE = 690
STEP = 95
X = [150 + 160 * i for i in range(6)]  # year boundaries


def draw():
    b = poly([(130, 230), (130, 790), (990, 790)], MUTE, HAIR)
    b += label(150, 252, "price", MUTE, anchor="start", bg=False)
    for x in X[1:5]:
        b += line(x, 790, x, 806, MUTE, HAIR)
    b += label((X[0] + X[1]) / 2, 838, "year 1", MUTE)
    b += label((X[4] + X[5]) / 2, 838, "year 5", MUTE)
    # Year 1: same price for both.
    b += line(X[0], BASE, X[1], BASE, W, BOLD)
    # Green: every renewal offer is requoted back down.
    g = [(X[1], BASE)]
    for x in X[1:5]:
        g += [(x, BASE - STEP), (x + 45, BASE), (x + 160 if x != X[4] else X[5], BASE)]
    b += poly(g, G, BOLD)
    # Red: the renewal price, accepted every year.
    r = [(X[1], BASE)]
    for i, x in enumerate(X[1:5], 1):
        r += [(x, BASE - i * STEP), (X[i + 1], BASE - i * STEP)]
    b += poly(r, R, BOLD, dash=True)
    b += label(X[5], BASE - 4 * STEP - 44, "auto-renewed", R, anchor="end")
    b += label((X[2] + X[3]) / 2 + 40, BASE + 60, "requoted yearly", G)
    b += dim(975, BASE - 4 * STEP, 975, BASE)
    b += label(940, BASE - 2 * STEP + 10, "the gap", MUTE, anchor="end")
    return b
