"""Assemble the parts without glue first: a bad fit found dry costs nothing to fix."""
import math

from redgreen.draw import *

TITLE = "Dry fit first"
CAPTION = "Assembled without glue, every mistake is still free."
THEME = "craft"
ALT = ("Two board joints. Left: glued straight away, the upright, in dashed red, set leaning off a grey "
       "square outline, a cross. Right: the boards pushed together dry, the upright solid green and square, a tick, then a glue bottle.")

BASE = 700
TOP = BASE - 70  # top face of the flat board


def joint(x, tilt=0, color=W, dash=False):
    """A flat board with an upright board standing on its right end, leaning `tilt` degrees left."""
    b = rect(x, TOP, 300, 70, W, MID)
    ux = x + 230
    upright = poly([(0, 0), (70, 0), (70, -330), (0, -330)], color, MID, dash, close=True)
    return b + group(upright, ux, TOP, -tilt)


def bottle(x):
    b = rect(x, 520, 80, 160, W, MID, r=10)
    b += poly([(x + 14, 520), (x + 40, 470), (x + 66, 520)], W, MID, close=True)
    return b + line(x + 40, 470, x + 40, 440, W, MID)


def draw():
    # Left: glued at once; the joint set out of square.
    tilt = 10
    ux = 330
    b = rect(ux, TOP - 330, 70, 330, DIM, HAIR)
    b += joint(100, tilt, R, dash=True)
    b += cross(200, 400, 70, R, BOLD)
    b += label(250, 780, "glued first", R)
    # Right: pushed together dry and square; glue comes after.
    b += line(470, 260, 470, 820, DIM, HAIR)
    b += joint(530, 0, G)
    b += check(660, 400, 80, G, BOLD)
    b += label(680, 780, "fitted dry", G)
    b += bottle(865)
    b += label(905, 780, "glue last", MUTE)
    return b
