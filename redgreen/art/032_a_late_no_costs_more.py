"""Every day a doomed commitment survives, more is built on it and the exit gets dearer."""
from redgreen.draw import *

TITLE = "A late no costs more"
CAPTION = "The cheapest moment to decline is the first one."
THEME = "work"
ALT = ("A cost-over-time chart. A green dot sits at the origin, labelled no, day 1. A dashed red curve "
       "climbs from it ever more steeply to a large red cross at the top right, labelled no, week 6.")


def draw():
    ox, oy = 130, 790
    b = poly([(ox, 240), (ox, oy), (990, oy)], MUTE, HAIR)
    b += label(150, 262, "cost", MUTE, anchor="start", bg=False)
    b += label(990, 838, "time", MUTE, anchor="end", bg=False)
    sx, sy = 190, 745
    ex, ey = 900, 300
    b += path(f"M{sx} {sy} C520 {sy} 760 640 {ex - 14} {ey + 26}", R, BOLD, dash=True)
    b += cross(ex, ey, 76, R, 14)
    b += dot(sx, sy, 22, G)
    b += label(sx, sy - 52, "no, day 1", G, anchor="start")
    b += label(ex - 60, ey - 10, "no, week 6", R, anchor="end")
    return b
