"""Evidence that fits is easy to collect; the points that miss decide whether the idea holds."""
from redgreen.draw import *

TITLE = "Look off the line"
CAPTION = "Five fits prove nothing if fifteen points miss."
THEME = "thinking"
ALT = ("A scatter of twenty dots. Five white dots lie on a straight line, circled by a dashed red loop labelled 5 fit. "
       "The fifteen other dots, far from the line, are solid green, labelled 15 miss.")

FIT = [(220, 700), (370, 610), (520, 520), (670, 430), (820, 340)]
MISS = [(160, 330), (260, 420), (200, 520), (330, 300), (430, 380), (300, 790), (420, 760), (470, 270),
        (560, 700), (640, 790), (700, 640), (800, 740), (880, 560), (940, 680), (620, 250)]


def draw():
    b = poly([(110, 220), (110, 830), (990, 830)], MUTE, HAIR)
    (x1, y1), (x2, y2) = FIT[0], FIT[-1]
    b += line(x1 - 60, y1 + 36, x2 + 60, y2 - 36, W, HAIR)
    # Red: a dashed loop around the five that fit.
    import math
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    ext = 75
    ux, uy = (x2 - x1), (y2 - y1)
    L = math.hypot(ux, uy)
    ux, uy = ux / L, uy / L
    p1 = (x1 - ux * ext, y1 - uy * ext)
    p2 = (x2 + ux * ext, y2 + uy * ext)
    rx, ry = L / 2 + ext, 58
    b += path(f"M{p1[0]:.1f} {p1[1]:.1f} A{rx:.1f} {ry} {ang:.1f} 1 1 {p2[0]:.1f} {p2[1]:.1f} "
              f"A{rx:.1f} {ry} {ang:.1f} 1 1 {p1[0]:.1f} {p1[1]:.1f}", R, MID, dash=True)
    for x, y in FIT:
        b += dot(x, y, 15, W)
    for x, y in MISS:
        b += dot(x, y, 15, G)
    b += label(980, 290, "5 fit", R, anchor="end")
    b += label(980, 800, "15 miss", G, anchor="end")
    return b
