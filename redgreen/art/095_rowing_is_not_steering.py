"""Effort without a shared direction cancels itself out."""
import math

from redgreen.draw import *

TITLE = "Rowing is not steering"
CAPTION = "Eight people pulling hard can add up to zero knots."
THEME = "teams"
ALT = ("Two rowing boats seen from above, eight rowers each. Top: four dashed red arrows on one side pull forward, four on the other "
       "pull back, and a red cross marks the boat going nowhere. Bottom: eight parallel green arrows and one long green arrow ahead.")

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
        y = cy + side * 70
        dx, dy = math.cos(math.radians(a)), -math.sin(math.radians(a))
        b += arrow(x - 30 * dx, y - 30 * dy, x + 44 * dx, y + 44 * dy, color, MID, dash)
    return b


def draw():
    # The trap: everyone pulls hard, three ways.
    cy = 390
    b = crew(CX, cy, (0, 180, 0, 180, 0, 180, 0, 180), R, True)
    b += cross(CX + 330, cy, 56, R, BOLD)
    b += label(X0, 250, "4 each way · 0 knots", R, anchor="start")
    # What works: the same eight, one way.
    cy = 700
    b += crew(CX, cy, (0,) * 8, G, False)
    b += arrow(CX + 240, cy, X1 - 10, cy, G, BOLD)
    b += label(X0, 592, "8 one way · 9 knots", G, anchor="start")
    return b
