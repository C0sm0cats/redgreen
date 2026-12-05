"""Exponential backoff: retries that wait give the failing service room to recover."""
from redgreen.draw import *

TITLE = "Wait longer each retry"
CAPTION = "A thousand instant retries is an attack on yourself."
THEME = "engineering"
ALT = ("A server box on the right. Top: a wall of dashed red arrows hits it all at once. Bottom: green retry "
       "dots spaced 1, 2, 4 and 8 seconds apart along a line, the last arrow reaching the server with a tick.")

SX = 830


def draw():
    b = rect(SX, 230, 140, 560, W, BOLD, r=10)
    b += "".join(line(SX + 25, y, SX + 115, y, W, MID) for y in (300, 370, 440))
    # the trap: everybody retries now
    for i in range(6):
        b += arrow(150, 250 + i * 34, SX - 30, 250 + i * 34, R, MID, dash=True)
    b += label(150, 500, "1,000 retries at once", R, anchor="start")
    # what works: back off, doubling
    axis, unit, x0 = 700, 40, 150
    xs = [x0 + unit * t for t in (0, 1, 3, 7, 15)]
    b += line(xs[0], axis, xs[-1], axis, G, MID)
    b += "".join(dot(x, axis, 15, G) for x in xs)
    for (a, c), s in zip(zip(xs, xs[1:]), (1, 2, 4, 8)):
        b += label((a + c) / 2, axis + 62, f"{s}s", MUTE, size=28)
    b += arrow(xs[-1] + 25, axis, SX - 25, axis, G, BOLD)
    b += check(SX + 70, 700, 60, G)
    b += label(150, 620, "4 retries · 15 s", G, anchor="start")
    return b
