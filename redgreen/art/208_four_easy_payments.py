"""Splitting a price into instalments makes each slice look small next to the other bills."""
from redgreen.draw import *

TITLE = "Four easy payments"
CAPTION = "Four payments of 99 is one payment of 396."
THEME = "money"
ALT = ("Left: four short dashed red blocks side by side on a baseline, labelled 4 × 99, feels like 99. "
       "Right: the same four blocks stacked into one tall solid green column, labelled 396.")

def draw():
    base = 780
    b = line(100, base, 980, base, MUTE, HAIR)
    # The trap: each slice is judged alone.
    for i in range(4):
        b += rect(130 + 100 * i, base - 120, 80, 120, R, MID, dash=True)
    b += label(320, 600, "4 × 99", R)
    b += label(320, 835, "feels like 99", MUTE)
    # What works: stack the slices and read the real price.
    b += rect(680, base - 480, 160, 480, G, MID, fill=G)
    for y in (base - 120, base - 240, base - 360):
        b += line(680, y, 840, y, BG, MID)
    b += label(760, 260, "396", G, size=44)
    return b
