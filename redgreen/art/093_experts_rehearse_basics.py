"""Expertise is a broad base of fundamentals, not a tall stack of tricks."""
from redgreen.draw import *

TITLE = "Experts rehearse basics"
CAPTION = "Advanced is basic, done a thousand times."
THEME = "learning"
ALT = ("On one ground line, two stacks of blocks. Left: a tall, narrow tower of dashed red blocks leaning over, "
       "labelled tricks. Right: a wide solid green pyramid whose bottom row is the largest, labelled basics.")

GROUND = 760
BW, BH = 76, 52


def draw():
    b = line(X0 + 4, GROUND, X1 - 4, GROUND, W, MID)
    # The trap: tricks stacked on nothing, each one a little further out.
    x = 200
    for i in range(9):
        lean = 3.2 * i * i
        b += rect(x + lean - BW / 2, GROUND - 6 - (i + 1) * (BH + 6) + 6, BW, BH, R, MID, dash=True, r=4)
    b += label(200, 812, "tricks", R)
    # What works: a wide base of basics, rows narrowing upwards.
    cx, w, h, gap = 700, 84, 56, 8
    for row, count in enumerate((5, 4, 3, 2, 1)):
        y = GROUND - 6 - (row + 1) * (h + gap) + gap
        left = cx - (count * w + (count - 1) * gap) / 2
        for k in range(count):
            b += rect(left + k * (w + gap), y, w, h, G, MID, fill=G, r=4)
    b += label(700, 812, "basics", G)
    return b
