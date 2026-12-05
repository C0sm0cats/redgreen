"""Each grit removes the scratches of the one before; skipping leaves the coarse ones in."""
from redgreen.draw import *

TITLE = "Skip no grits"
CAPTION = "Skip from 80 to 240 and the 80 scratches stay."
THEME = "craft"
ALT = ("Four columns, grits 80, 120, 180, 240. Top row: a deep scratched profile jumps by a dashed red arc "
       "over two empty grey boxes straight to 240, where the same scratches remain in dashed red. Below: green profiles get finer "
       "at each grit until the surface is flat.")

XS = (190, 420, 650, 880)
HALF = 105


def profile(cx, y, depth, color, dash=False, w=MID, n_teeth=6):
    if depth == 0:
        return line(cx - HALF, y, cx + HALF, y, color, BOLD)
    step = 2 * HALF / (n_teeth * 2)
    pts = [(cx - HALF + i * step, y + (depth if i % 2 else 0)) for i in range(n_teeth * 2 + 1)]
    return poly(pts, color, w, dash)


def draw():
    b = ""
    for x, g in zip(XS, ("80", "120", "180", "240")):
        b += label(x, 255, g, MUTE)
    # Red row.
    top = 450
    for x in XS[1:3]:
        b += rect(x - 105, top - 10, 210, 80, DIM, HAIR)
    b += profile(XS[0], top, 60, W, w=BOLD)
    b += arrow(XS[0] + 30, top - 30, XS[3] - 30, top - 30, R, MID, dash=True, bend=-34)
    b += profile(XS[3], top, 60, R, dash=True, w=MID)
    b += label(XS[3], top + 110, "80 scratches", R)
    # Green row.
    low = 690
    depths = (60, 32, 14, 0)
    for i, (x, d) in enumerate(zip(XS, depths)):
        b += profile(x, low, d, W if i == 0 else G, w=BOLD)
    b += label(XS[3], low + 110, "flat", G)
    return b
