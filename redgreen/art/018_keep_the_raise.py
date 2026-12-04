"""Lifestyle creep: when spending rises with every raise, income grows and savings do not."""
from redgreen.draw import *

TITLE = "Keep the raise"
CAPTION = "Income is the line. Freedom is the gap beneath it."
THEME = "money"
ALT = ("A chart over years. Income rises as a thick white line. A dashed red spending line rises glued just "
       "beneath it. A solid green spending line stays almost flat, and the widening gap above it is "
       "measured and labelled kept.")

AX, AY = 110, 790          # chart origin
X_END = 960


def income(x):
    t = (x - AX) / (X_END - AX)
    return AY - 110 - 400 * t ** 1.3


def draw():
    b = line(AX, AY, X_END + 20, AY, MUTE, HAIR) + line(AX, AY, AX, 250, MUTE, HAIR)
    xs = list(range(AX + 10, X_END + 1, 10))
    b += poly([(x, income(x)) for x in xs], W, BOLD)
    b += poly([(x, income(x) + 30) for x in xs], R, MID, dash=True)
    green = lambda x: income(AX) + 30 - 40 * (x - AX) / (X_END - AX)
    b += poly([(x, green(x)) for x in xs], G, BOLD)
    b += dim(X_END - 70, green(X_END - 70) - 24, X_END - 70, income(X_END - 70) + 24, G, MID)
    b += label(X_END - 50, (green(X_END) + income(X_END)) / 2 + 40, "kept", G, anchor="start")
    b += label(560, income(560) - 34, "income", W, anchor="end")
    b += label(560, income(560) + 86, "spent it all", R, anchor="start")
    b += label(560, green(560) + 56, "spent the same", G)
    b += label(X_END + 20, AY + 46, "years", MUTE, anchor="end")
    return b
