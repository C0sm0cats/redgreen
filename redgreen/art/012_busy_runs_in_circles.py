"""Activity that returns to where it started feels like work and moves nothing."""
import math

from redgreen.draw import *

TITLE = "Busy runs in circles"
CAPTION = "Forty laps of the inbox. Zero metres of the project."
THEME = "work"
ALT = ("A tight dashed red loop in four arrowed quarters circles back to a white start dot, labelled 40 laps "
       "and 0 m. From the same dot one straight solid green arrow leaves to the right towards a flag.")

CXL, CYL, RL = 325, 520, 210     # the loop
SX, SY = CXL + RL, CYL           # the dot both paths leave from


def head(a, color):
    """An arrowhead on the loop at angle a (degrees, clockwise from 12), pointing clockwise."""
    t = math.radians(a)
    x, y = CXL + RL * math.sin(t), CYL - RL * math.cos(t)
    dx, dy = math.cos(t), math.sin(t)  # clockwise tangent
    h = 36
    return poly([(x - h * dx - h * 0.8 * dy, y - h * dy + h * 0.8 * dx), (x, y),
                 (x - h * dx + h * 0.8 * dy, y - h * dy - h * 0.8 * dx)], color, 9)


def draw():
    b = ""
    for a0, a1 in ((101, 170), (190, 260), (280, 350), (370, 436)):  # four quarters, back into the dot
        b += arc(CXL, CYL, RL, a0, a1 - 6, R, BOLD, dash=True) + head(a1, R)
    b += label(CXL, CYL - 8, "40 laps", R)
    b += label(CXL, CYL + 46, "0 m", MUTE)
    b += arrow(SX + 34, SY, 855, SY, G, BOLD)
    b += flag(900, SY, 160, W)
    b += dot(SX, SY, 22, W)
    b += label(700, SY - 50, "1 trip · 400 m", G)
    return b
