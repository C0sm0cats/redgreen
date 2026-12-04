"""Effort without a shared direction cancels itself out."""
import math

from redgreen.draw import *

TITLE = "Rowing is not steering"
CAPTION = "Eight people pulling hard, in three directions."
THEME = "teams"
ALT = ("Two rowing boats seen from above, eight rowers each. Top: dashed red arrows pull three different ways and "
       "a dashed red track loops round in a circle. Bottom: eight parallel green arrows and one long straight green arrow ahead.")

CX = 360
SEAT = 43


def hull(cx, cy, length=420, half=40):
    l2 = length / 2
    pts = [(cx - l2, cy), (cx - l2 + 70, cy - half), (cx + l2 - 90, cy - half), (cx + l2, cy),
           (cx + l2 - 90, cy + half), (cx - l2 + 70, cy + half)]
    return poly(pts, W, MID, close=True)


def crew(cx, cy, angles, color, dash):
    """Eight rowers; each pulls an arrow from the gunwale on alternate sides."""
    b = hull(cx, cy)
    for i, a in enumerate(angles):
        x = cx - 150 + i * SEAT
        b += dot(x, cy, 11, W)
        side = -1 if i % 2 else 1
        y = cy + side * 62
        dx, dy = math.cos(math.radians(a)), -math.sin(math.radians(a))
        b += arrow(x - 22 * dx, y - 22 * dy, x + 30 * dx, y + 30 * dy, color, MID, dash)
    return b


def draw():
    # The trap: everyone pulls hard, three ways.
    cy = 370
    b = crew(CX, cy, (240, 120, 0, 120, 240, 0, 240, 120), R, False)
    lx, r = CX + 380, 80
    at = lambda a: (lx + r * math.sin(math.radians(a)), cy + r - r * math.cos(math.radians(a)))
    b += line(CX + 232, cy, lx, cy, R, MID, dash=True) + arc(lx, cy + r, r, 0, 300, R, MID, dash=True)
    b += arrow(*at(300), *at(352), R, MID, dash=True, bend=-9)   # the course closes on itself
    b += label(X0, 262, "3 directions", R, anchor="start")
    # What works: the same eight, one way.
    cy = 700
    b += crew(CX, cy, (0,) * 8, G, False)
    b += arrow(CX + 240, cy, X1 - 10, cy, G, BOLD)
    b += label(X0, 592, "1 direction", G, anchor="start")
    return b
