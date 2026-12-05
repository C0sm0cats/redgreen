"""Glue that holds its own weight is not yet glue that holds a load."""
import math

from redgreen.draw import *

TITLE = "Set is not cured"
CAPTION = "Glue grips in ten minutes and holds fully in a day."
THEME = "craft"
ALT = ("Two glued beams sticking out from a wall, each with a weight hanging from its end. "
       "Top: unclamped at 10 minutes, the dashed red outer half droops and the joint gapes under a cross. "
       "Bottom: unclamped at 24 hours, the beam stays level, with a green tick.")

WALL, JOINT, END, T = 130, 450, 900, 64


def weight(x, y, rope=60):
    """Rope from (x, y) and a weight below it."""
    return line(x, y, x, y + rope, W, MID) + rect(x - 45, y + rope, 90, 70, W, MID, fill=W)


def draw():
    b = line(WALL, 210, WALL, 840, W, BOLD)
    # Top: clamp off at ten minutes, the joint opens at the top.
    y, a = 270, math.radians(20)
    length = END - JOINT
    hinge = (JOINT + 26, y + T)
    rot = lambda u, v: (hinge[0] + u * math.cos(a) - v * math.sin(a), hinge[1] + u * math.sin(a) + v * math.cos(a))
    b += rect(WALL, y, JOINT - WALL, T, W, MID)
    b += poly([rot(0, 0), rot(length, 0), rot(length, -T), rot(0, -T)], R, MID, dash=True, close=True)
    b += cross(JOINT + 30, y - 40, 44)
    ex, ey = rot(length - 50, 0)
    b += weight(ex, ey, 40)
    b += label(WALL + 30, y + T + 64, "clamp off at 10 min", R, anchor="start")
    # Bottom: clamp off at a day, the joint holds.
    y = 640
    b += rect(WALL, y, JOINT - WALL, T, W, MID)
    b += rect(JOINT, y, length, T, G, MID)
    b += weight(END - 50, y + T)
    b += check(JOINT, y - 50, 56, G, BOLD)
    b += label(WALL + 30, y + T + 64, "clamp off at 24 h", G, anchor="start")
    return b
