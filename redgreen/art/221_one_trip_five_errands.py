"""Batching errands into one loop halves the trips and saves the days."""
import math

from redgreen.draw import *

TITLE = "One trip, five errands"
CAPTION = "Five errands on five days cross town ten times."
THEME = "life"
ALT = ("Two maps, each with a house in the middle and five shops around it. Left: five dashed red spokes "
       "from the house to each shop and back. Right: one solid green loop from the house through all five shops and home.")

R_SHOP = 170


def house(x, y, s=34, color=W):
    return poly([(x - s, y + s), (x - s, y - s * 0.2), (x, y - s), (x + s, y - s * 0.2), (x + s, y + s)],
                color, MID, close=True, fill=color)


def shops(cx, cy):
    return [(cx + R_SHOP * math.sin(math.radians(a)), cy - R_SHOP * math.cos(math.radians(a)))
            for a in (0, 72, 144, 216, 288)]


def shop(x, y):
    return rect(x - 26, y - 26, 52, 52, W, MID)


def draw():
    b = ""
    # Left: one errand a day, out and back.
    lc = (295, 500)
    for x, y in shops(*lc):
        d = math.hypot(x - lc[0], y - lc[1])
        ux, uy = (x - lc[0]) / d, (y - lc[1]) / d
        px, py = -uy * 9, ux * 9
        b += line(lc[0] + ux * 60 + px, lc[1] + uy * 60 + py, x - ux * 34 + px, y - uy * 34 + py, R, MID, dash=True)
        b += line(lc[0] + ux * 60 - px, lc[1] + uy * 60 - py, x - ux * 34 - px, y - uy * 34 - py, R, MID, dash=True)
        b += shop(x, y)
    b += house(*lc)
    b += label(lc[0], 790, "5 days · 10 crossings", R)
    # Right: one loop.
    rc = (785, 500)
    s = shops(*rc)
    b += poly([rc] + s + [rc], G, BOLD)
    for x, y in s:
        b += rect(x - 26, y - 26, 52, 52, W, MID, fill=BG)
    b += house(*rc)
    b += label(rc[0], 790, "1 day · 1 loop", G)
    return b
