"""Time spent on a guide is repaid by every cut after the first."""
import math

from redgreen.draw import *

TITLE = "Build the jig first"
CAPTION = "The second cut should be easier than the first."
THEME = "craft"
ALT = ("Two white planks. The top one has five wavy dashed red cuts, each a different wobble and spacing. "
       "The bottom one sits under a solid white rail with five slots; a straight green cut runs through each, evenly spaced.")

LEFT, RIGHT, PH = 130, 970, 140
# Freehand: (x, wobble amplitude, waves, lean)
FREEHAND = [(240, 10, 1.5, -18), (390, 15, 1.0, 26), (515, 8, 2.0, 6), (705, 13, 1.2, -30), (850, 11, 1.7, 14)]


def draw():
    top, bot = 262, 612
    b = rect(LEFT, top, RIGHT - LEFT, PH, W, MID)
    for x, a, waves, lean in FREEHAND:
        y0, y1 = top - 22, top + PH + 22
        pts = [(x + a * math.sin(waves * 2 * math.pi * t + x) + lean * (t - 0.5), y0 + t * (y1 - y0))
               for t in [i / 24 for i in range(25)]]
        b += poly(pts, R, BOLD, dash=True)
    b += label(LEFT, 470, "freehand", R, anchor="start")
    b += label(RIGHT, 470, "5 cuts · 6 widths", MUTE, anchor="end")
    # The jig: one rail, built once, that every cut starts from.
    b += rect(LEFT - 20, bot - 74, RIGHT - LEFT + 40, 48, W, MID, fill=W)
    b += rect(LEFT, bot, RIGHT - LEFT, PH, W, MID)
    for i in range(5):
        x = LEFT + (RIGHT - LEFT) * (i + 1) / 6
        b += rect(x - 14, bot - 76, 28, 52, BG, HAIR, fill=BG)  # a slot in the rail
        b += line(x, bot - 70, x, bot + PH + 22, G, BOLD)
    b += label(LEFT, 820, "on a jig", G, anchor="start")
    b += label(RIGHT, 820, "5 cuts · 1 width", MUTE, anchor="end")
    return b
