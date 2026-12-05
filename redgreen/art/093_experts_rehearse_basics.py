"""Experts spend most of their practice on fundamentals; amateurs spend it on tricks."""
import math

from redgreen.draw import *

TITLE = "Experts rehearse basics"
CAPTION = "Amateurs call scales boring. Pros call them the job."
THEME = "learning"
ALT = ("Two clock faces for one hour of practice. Left, labelled amateur: a solid green wedge of 10 minutes of "
       "scales, the other 50 a dashed red wedge, tricks. Right, labelled pro: 40 minutes of scales in green, 20 in red.")

CY, RIM, WEDGE = 505, 185, 150


def sector(cx, minutes, color, dash, fill, start=0):
    """A wedge from `start` minutes past the hour, clockwise, covering `minutes` of the hour."""
    a0, a1 = math.radians(start * 6), math.radians((start + minutes) * 6)
    x0, y0 = cx + WEDGE * math.sin(a0), CY - WEDGE * math.cos(a0)
    x, y = cx + WEDGE * math.sin(a1), CY - WEDGE * math.cos(a1)
    large = int(minutes > 30)
    d = f"M{cx} {CY} L{n(x0)} {n(y0)} A{WEDGE} {WEDGE} 0 {large} 1 {n(x)} {n(y)} Z"
    return path(d, color, MID, dash, fill)


def clock(cx):
    b = circle(cx, CY, RIM, W, MID)
    for k in range(12):
        a = math.radians(k * 30)
        r0 = RIM - (26 if k % 3 == 0 else 14)
        b += line(cx + r0 * math.sin(a), CY - r0 * math.cos(a), cx + (RIM - 4) * math.sin(a),
                  CY - (RIM - 4) * math.cos(a), MUTE, HAIR)
    return b


def draw():
    left, right = 300, 780
    b = clock(left) + sector(left, 50, R, True, None, start=10) + sector(left, 10, G, False, G)
    b += dot(left, CY, 10, W)
    b += label(left, CY - RIM - 40, "amateur", MUTE)
    b += label(left - 50, CY + 60, "tricks", R)
    b += label(left, CY + RIM + 64, "10 min of scales", G)
    b += clock(right) + sector(right, 20, R, True, None, start=40) + sector(right, 40, G, False, G)
    b += dot(right, CY, 10, W)
    b += label(right, CY - RIM - 40, "pro", MUTE)
    b += label(right, CY + RIM + 64, "40 min of scales", G)
    return b
