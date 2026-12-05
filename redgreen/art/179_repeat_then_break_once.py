"""Contrast needs a baseline: one break in a pattern stands out, eight differences do not."""
from redgreen.draw import *

TITLE = "Repeat, then break once"
CAPTION = "A surprise needs a pattern to be surprising against."
THEME = "creativity"
ALT = ("Two rows of eight shapes. Top: eight different shapes in dashed red, none standing out. "
       "Bottom: seven identical white squares and one green square turned on its corner.")

S, STEP, LEFT = 84, 113, 106


def reg(cx, cy, n_, r, rot=0):
    return [(cx + r * math.sin(math.radians(rot + i * 360 / n_)), cy - r * math.cos(math.radians(rot + i * 360 / n_)))
            for i in range(n_)]


def draw():
    b = ""
    cy = 370
    for i in range(8):
        cx = LEFT + S / 2 + i * STEP
        r = S / 2
        shp = [lambda: circle(cx, cy, r, R, MID, True),
               lambda: poly(reg(cx, cy + 6, 3, r + 6), R, MID, True, close=True),
               lambda: rect(cx - r, cy - r, S, S, R, MID, True),
               lambda: poly(reg(cx, cy, 5, r + 2), R, MID, True, close=True),
               lambda: rect(cx - r, cy - r / 2, S, r, R, MID, True),
               lambda: poly(reg(cx, cy, 6, r + 2), R, MID, True, close=True),
               lambda: poly([p for k in range(5) for p in (reg(cx, cy, 5, r + 6)[k], reg(cx, cy, 5, r / 2, 36)[k])],
                            R, MID, True, close=True),
               lambda: rect(cx - r / 2, cy - r, r, S, R, MID, True)][i]
        b += shp()
    b += label(LEFT, 490, "8 breaks · 0 noticed", R, anchor="start")
    cy = 640
    for i in range(8):
        cx = LEFT + S / 2 + i * STEP
        if i == 5:
            b += poly(reg(cx, cy, 4, S / 2 * 1.3), G, MID, close=True, fill=G)
        else:
            b += rect(cx - S / 2, cy - S / 2, S, S, W, MID)
    b += label(LEFT + S / 2 + 5 * STEP, 770, "7 same · 1 noticed", G)
    return b
