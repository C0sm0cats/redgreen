"""Most decisions are two-way doors; save slow deliberation for the few that are not."""
from redgreen.draw import *

TITLE = "Which doors lock behind"
CAPTION = "Decide slowly only where you cannot walk back out."
THEME = "thinking"
ALT = ("Two white doors seen side-on. The left has a handle on both sides, a solid green two-way arrow above and a "
       "person already through. The right has one handle: a dashed red one-way arrow ends in a cross beyond it, "
       "and a person stops in front to think.")

GROUND = 760
DH = 400       # door height
H = 220        # figure height
KNOB_Y = GROUND - 0.70 * H + 2


def door(x):
    return line(x, GROUND - DH + 8, x, GROUND - 8, W, 16)


def knob(x, side):
    """A lever handle sticking out of the door at x, to the left (side=-1) or the right (+1)."""
    return line(x, KNOB_Y, x + side * 34, KNOB_Y, W, MID) + dot(x + side * 34, KNOB_Y, 10, W)


def draw():
    b = line(X0 + 3, GROUND, X1 - 3, GROUND, MUTE, HAIR)
    over = GROUND - DH - 50
    # What works: a handle on both sides, so walk through and see.
    gx = 290
    b += door(gx) + knob(gx - 8, -1) + knob(gx + 8, 1)
    b += fig(gx + 8 + 34 + 0.31 * H, GROUND, "point", H, W, flip=True)
    b += arrow(gx - 150, over, gx + 150, over, G, BOLD)
    b += arrow(gx + 150, over, gx - 150, over, G, BOLD)
    b += label(gx, GROUND + 64, "2 handles · try it", G)
    # The trap: no handle on the far side. The only place worth stopping to think.
    rx = 740
    b += door(rx) + knob(rx - 8, -1)
    b += fig(rx - 8 - 34 - 0.11 * H - 44, GROUND, "think", H, W)
    b += arrow(rx - 150, over, rx + 96, over, R, BOLD, dash=True)
    b += cross(rx + 150, over, 50, R, BOLD)
    b += cross(rx + 44, KNOB_Y, 34, R, MID)   # where the handle back would be
    b += label(rx + 30, GROUND + 64, "1 handle · no way back", R)
    return b
