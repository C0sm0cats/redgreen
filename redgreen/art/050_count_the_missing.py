"""Survivorship bias: the advice comes from the one who won, and the plan's losers are not in the room."""
from redgreen.draw import *

TITLE = "Count the missing"
CAPTION = "Nobody interviews the 18 who did the same and lost."
THEME = "thinking"
ALT = ("One solid green figure cheers on a small white podium. Beside it, eighteen faint grey figures stand in "
       "three rows inside a dashed red boundary.")


def draw():
    # What works: the one everybody sees.
    b = rect(120, 700, 200, 120, W, MID)
    b += fig(220, 700, "cheer", 240, G)
    b += label(220, 400, "1 winner", G)
    # The trap: the ones who did the same thing and are not here.
    cols, rows = 6, 3
    for r in range(rows):
        for k in range(cols):
            b += fig(470 + k * 92 + (r % 2) * 20, 440 + r * 165, "stand", 125, DIM)
    b += rect(420, 270, 570, 550, R, MID, dash=True, r=24)
    b += label(705, 236, "18 with the same plan", R)
    return b
