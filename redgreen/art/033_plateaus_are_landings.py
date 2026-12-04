"""Skill grows in jumps separated by long flats; the flats are where the next jump is prepared."""
from redgreen.draw import *

TITLE = "Plateaus are landings"
CAPTION = "Skill arrives in steps. The flat part is loading."
THEME = "learning"
ALT = ("A skill-over-time chart. A solid green staircase of long flats and short risers climbs to the right, "
       "a figure standing midway along one flat. A steeper dashed red straight line above it is labelled expected.")

FLATS = (170, 160, 210, 140, 140)
RISE = 100


def draw():
    ox, oy = 130, 800
    b = poly([(ox, 240), (ox, oy), (990, oy)], MUTE, HAIR)
    b += label(150, 262, "skill", MUTE, anchor="start", bg=False)
    b += label(990, 848, "time", MUTE, anchor="end", bg=False)
    x, y = 150, 780
    pts = [(x, y)]
    corners = []
    for i, f in enumerate(FLATS):
        x += f
        pts.append((x, y))
        corners.append((x, y))
        if i < len(FLATS) - 1:
            y -= RISE
            pts.append((x, y))
    b += line(150, 780, 590, 250, R, BOLD, dash=True)
    b += poly(pts, G, BOLD)
    fx = corners[1][0] + 105
    b += fig(fx, 580 - 6, "stand", 160)
    b += label(fx, 640, "plateau", MUTE)
    b += label(612, 268, "expected", R, anchor="start")
    b += label(x, y + 62, "actual", G, anchor="end")
    return b
