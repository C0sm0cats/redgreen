"""Every day a doomed commitment survives, more is built on it and the exit gets dearer."""
from redgreen.draw import *

TITLE = "A late no costs more"
CAPTION = "The cheapest moment to decline is the first one."
THEME = "work"
ALT = ("A floor with blocks. Left: one solid green block alone, pulled free by a green arrow, labelled no, day 1. "
       "Right: the same block in dashed red at the bottom of a leaning stack of five white blocks, a red arrow pulling it out, labelled no, week 6.")

BW, BH = 200, 80
FLOOR = 760
PULL = 112  # both arrows pull the block the same distance


def draw():
    b = line(90, FLOOR, 990, FLOOR, W, MID)
    # Day 1: the commitment stands alone. Saying no moves one block.
    lx = 320
    b += rect(lx - BW / 2, FLOOR - BH, BW, BH, G, MID, fill=G)
    b += arrow(lx - BW / 2 - 14, FLOOR - BH / 2, lx - BW / 2 - 14 - PULL, FLOOR - BH / 2, G, BOLD)
    b += label(lx, FLOOR + 62, "no, day 1", G)
    # Week 6: five things now rest on it. Saying no brings them down.
    rx = 720
    b += rect(rx - BW / 2, FLOOR - BH, BW, BH, R, BOLD, dash=True)
    b += arrow(rx - BW / 2 - 18, FLOOR - BH / 2, rx - BW / 2 - 18 - PULL, FLOOR - BH / 2, R, BOLD, dash=True)
    for k, dx in enumerate((12, -12, 10, 34)):
        b += rect(rx + dx - BW / 2, FLOOR - BH * (k + 2), BW, BH, W, MID)
    # The top block already tipping off the right edge, pivoting on the fourth block's top-right corner.
    b += group(rect(-BW, -BH, BW, BH, W, MID), rx + 34 + BW / 2, FLOOR - BH * 5, rotate=12)
    b += label(rx, FLOOR + 62, "no, week 6", R)
    b += label(rx - BW / 2 - 50, FLOOR - BH * 3.5 + 11, "5 built on it", MUTE, anchor="end")
    return b
