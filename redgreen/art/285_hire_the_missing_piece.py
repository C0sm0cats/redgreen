"""A team hires best by filling its gap, not by adding another copy of its strongest member."""
from redgreen.draw import *

TITLE = "Hire the missing piece"
CAPTION = "A clone of the team adds strength and keeps the gap."
THEME = "teams"
ALT = ("Two squares built from eight tiles with one empty cell. Left: a dashed red copy of an existing tile is "
       "stacked on top of it and the cell stays empty. Right: a solid green tile fills the empty cell.")

C = 120
HOLE = (2, 2)


def team(x, y):
    b = ""
    for r in range(3):
        for c in range(3):
            if (c, r) == HOLE:
                b += rect(x + c * C + 10, y + r * C + 10, C - 20, C - 20, MUTE, HAIR)
            else:
                b += rect(x + c * C + 8, y + r * C + 8, C - 16, C - 16, W, MID, fill=W, r=8)
    return b


def draw():
    lx, rx, y = 110, 610, 300
    b = team(lx, y)
    b += rect(lx + C + 8 + 26, y + 8 - 26, C - 16, C - 16, R, BOLD, dash=True, fill=BG, r=8)
    b += label(lx + 1.5 * C, 760, "one more of us", R)
    b += label(lx + 2.5 * C, y + 2.5 * C + 11, "gap", MUTE)
    b += team(rx, y)
    b += rect(rx + 2 * C + 8, y + 2 * C + 8, C - 16, C - 16, G, MID, fill=G, r=8)
    b += label(rx + 1.5 * C, 760, "the missing skill", G)
    return b
