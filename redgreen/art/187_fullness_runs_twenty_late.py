"""The signal that you have eaten enough arrives about twenty minutes after you have."""
from redgreen.draw import *

TITLE = "Fullness runs twenty late"
CAPTION = "The stomach reports full about twenty minutes late."
THEME = "health"
ALT = ("A meal timeline in minutes, with a grey line marked full at 20. Top: one plate eaten in five minutes, "
       "then a dashed red second plate, eaten before the full mark. Bottom: one plate stretched as a solid "
       "green bar that ends at 20 minutes.")


def plate(cx, cy, color=W, dash=False):
    return circle(cx, cy, 50, color, MID, dash=dash) + circle(cx, cy, 32, color, HAIR, dash=dash)


def draw():
    x0, k = 160, 32  # px per minute
    x = lambda t: x0 + k * t
    b = line(x0, 790, x(25), 790, MUTE, HAIR)
    for t in (0, 5, 10, 15, 20, 25):
        b += line(x(t), 790, x(t), 804, MUTE, HAIR)
    b += label(x(0), 840, "0", MUTE, bg=False) + label(x(25), 840, "25 min", MUTE, anchor="end", bg=False)
    # The moment the body says "enough".
    b += line(x(20), 250, x(20), 760, MUTE, HAIR)
    b += label(x(20), 240, "full", MUTE)
    # The trap: eat fast, and a second plate fits in before the signal.
    top = 420
    b += plate(x(2.5), top - 85) + line(x(0), top, x(5), top, W, BOLD)
    b += plate(x(9), top - 85, R, True) + line(x(6), top, x(12), top, R, BOLD, dash=True)
    b += label(x(9), top + 60, "2nd plate", R)
    b += label(x(16), top - 30, "not full yet", MUTE)
    # What works: one plate over twenty minutes.
    low = 680
    b += plate(x(10), low - 85) + line(x(0), low, x(20), low, G, BOLD)
    b += label(x(10), low + 60, "1 plate, slow", G)
    return b
