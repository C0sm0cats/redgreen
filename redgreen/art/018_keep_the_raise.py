"""Lifestyle creep: when spending rises with every raise, income grows and savings do not."""
from redgreen.draw import *

TITLE = "Keep the raise"
CAPTION = "Income is the line. What you keep is the gap under it."
THEME = "money"
ALT = ("A chart over years. Income rises as a white line. A thick dashed red spending line rises glued just "
       "beneath it. A solid green spending line stays almost flat, and the widening gap above it is "
       "measured and labelled kept.")

AX, AY = 110, 790          # chart origin
X_END = 960


def income(x):
    t = (x - AX) / (X_END - AX)
    return AY - 110 - 400 * t ** 1.3


def draw():
    b = line(AX, AY, X_END + 20, AY, MUTE, HAIR) + line(AX, AY, AX, 250, MUTE, HAIR)
    xs = list(range(AX + 10, 941, 10))
    b += poly([(x, income(x)) for x in xs], W, MID)
    b += poly([(x, income(x) + 44) for x in xs], R, BOLD, dash=True)
    green = lambda x: income(AX) + 44 - 40 * (x - AX) / (X_END - AX)
    b += poly([(x, green(x)) for x in xs], G, BOLD)
    b += dot(AX + 10, income(AX + 10) + 44, 14, W)
    b += dim(978, green(940), 978, income(940), G, MID)
    b += label(955, (green(940) + income(940)) / 2 + 11, "kept", G, anchor="end")
    b += label(440, income(440) - 56, "income", W)
    b += label(700, 615, "spent it all", R)
    b += label(560, green(560) + 56, "spent the same", G)
    b += label(X_END + 20, AY + 46, "years", MUTE, anchor="end")
    return b
