"""Averages from few data points swing to the extremes; large samples settle near the truth."""
from redgreen.draw import *

TITLE = "Small samples swing"
CAPTION = "Three reviews can say five stars. Three hundred won’t."
THEME = "thinking"
ALT = ("Two 1-to-5 rating scales. Top: three review dots; the average sits at 5.0 but a dashed red range "
       "spans 3.0 to 5.0. Bottom: a dense block of 300 review dots; the average 4.6 sits in a short solid green range, 4.5 to 4.7.")

BX, BW = 520, 440  # rating scale: 1 at BX, 5 at BX + BW


def sx(v):
    return BX + (v - 1) / 4 * BW


def track(y):
    b = line(BX, y, BX + BW, y, DIM, MID)
    for v in range(1, 6):
        b += line(sx(v), y - 16, sx(v), y + 16, DIM, HAIR)
    b += label(BX, y - 44, "1", MUTE) + label(BX + BW, y - 44, "5", MUTE)
    return b


def draw():
    b = ""
    y1, y2 = 340, 650
    for i in range(3):
        b += dot(150 + i * 60, y1, 14)
    b += label(210, y1 + 80, "3 reviews", MUTE)
    b += track(y1)
    b += dim(sx(3.0), y1, sx(5.0), y1, R, BOLD, tick=26, dash=True)
    b += dot(sx(5.0), y1, 13, W)
    b += label((sx(3.0) + sx(5.0)) / 2, y1 + 80, "3.0 to 5.0", R)
    cols, rows, step = 25, 12, 14
    for i in range(cols * rows):
        b += dot(110 + (i % cols) * step, y2 - 77 + (i // cols) * step, 4.5)
    b += label(110 + (cols - 1) * step / 2, y2 + 130, "300 reviews", MUTE)
    b += track(y2)
    b += dim(sx(4.5), y2, sx(4.7), y2, G, BOLD, tick=26)
    b += dot(sx(4.6), y2, 9, W)
    b += label(990, y2 + 80, "4.5 to 4.7", G, anchor="end")
    return b
