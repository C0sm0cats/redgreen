"""Quality you only apply where it will be seen is not quality, it is presentation."""
from redgreen.draw import *

TITLE = "Finish the back"
CAPTION = "Care shows most where nobody is supposed to look."
THEME = "craft"
ALT = ("Two embroidered patches, each shown front and back. Both fronts are white squares stitched with a diamond. "
       "One back is a dashed red tangle of threads with two loose tails; the other is a solid "
       "green square with the same diamond, as neat as the front.")

TOP, S = 420, 190  # top edge and size of every patch
GAP = 36


def diamond(x, color):
    cx, cy, r = x + S / 2, TOP + S / 2, 58
    return poly([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], color, BOLD, close=True)


def front(x):
    return rect(x, TOP, S, S, W, MID) + diamond(x, W)


def tangle(x):
    b = rect(x, TOP, S, S, R, MID, dash=True)
    threads = [(28, 40, 160, 150), (30, 150, 165, 50), (95, 22, 70, 168), (22, 95, 168, 110), (50, 30, 150, 170)]
    for x1, y1, x2, y2 in threads:
        b += line(x + x1, TOP + y1, x + x2, TOP + y2, R, MID, dash=True)
    for tx in (60, 128):  # loose ends hanging past the edge
        b += path(f"M{x + tx} {TOP + S - 18} q12 30 -4 {58}", R, MID, dash=True)
    return b


def neat(x):
    return rect(x, TOP, S, S, G, MID) + diamond(x, G)


def draw():
    a, c = 88, 576
    b = front(a) + tangle(a + S + GAP) + front(c) + neat(c + S + GAP)
    b += line(CX, 330, CX, 790, DIM, HAIR)
    for x in (a, c):
        b += label(x + S / 2, TOP - 40, "front", MUTE)
        b += label(x + 3 * S / 2 + GAP, TOP - 40, "back", MUTE)
    b += label(a + 3 * S / 2 + GAP, TOP + S + 110, "tangle", R)
    b += label(c + 2 * S + GAP, TOP + S + 110, "as neat as the front", G, anchor="end")
    return b
