"""Shared ownership lets each owner assume the other one has it."""
from redgreen.draw import *

TITLE = "Two owners is none"
CAPTION = "When everyone is responsible, the task waits."
THEME = "teams"
ALT = ("Left: a white box sits on the ground between two figures, each pointing at the other along a dashed red "
       "arrow. Right: one solid green figure walks away carrying the same box.")

GROUND, H = 790, 300


def box(x, y):
    """A parcel, bottom-left corner on (x, y)."""
    return rect(x, y - 80, 100, 80, W, MID, fill=W) + line(x + 50, y - 80, x + 50, y - 50, BG, MID)


def draw():
    b = line(CX, 230, CX, 810, DIM, HAIR)
    # Two owners: each one points at the other, the box stays where it is.
    l, r = 140, 460
    b += line(95, GROUND, 505, GROUND, W, MID)
    b += fig(l, GROUND, "point", H, W) + fig(r, GROUND, "point", H, W, flip=True)
    b += box(250, GROUND)
    hl, hr = joints(l, GROUND, "point", H)["hand_front"], joints(r, GROUND, "point", H, True)["hand_front"]
    tl, tr = joints(l, GROUND, "point", H)["top"], joints(r, GROUND, "point", H, True)["top"]
    b += arrow(hl[0] + 6, hl[1] - 22, tr[0] + 4, tr[1] - 26, R, MID, dash=True, bend=-130)
    b += arrow(hr[0] - 6, hr[1] - 22, tl[0] - 4, tl[1] - 26, R, MID, dash=True, bend=130)
    b += label(300, 846, "2 owners", R)
    # One owner: the box is moving.
    b += line(575, GROUND, 985, GROUND, W, MID)
    j = joints(750, GROUND, "carry", H)
    b += fig(750, GROUND, "carry", H, G)
    b += box(j["hand_front"][0] - 12, j["hand_front"][1] + 36)
    b += label(780, 846, "1 owner", G)
    return b
