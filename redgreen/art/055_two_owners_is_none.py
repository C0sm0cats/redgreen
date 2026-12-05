"""Shared ownership lets each owner assume the other one has it."""
from redgreen.draw import *

TITLE = "Two owners is none"
CAPTION = "Each one is sure the other one has it."
THEME = "teams"
ALT = ("Left: a white box sits on the ground between two figures, each pointing at the other along a dashed red "
       "arrow, labelled day 9, still here. Right: one solid green figure carries the same box away, labelled day 1, gone.")

GROUND, H = 820, 250


def box(x, y):
    """A parcel, bottom-left corner on (x, y)."""
    return rect(x, y - 80, 100, 80, W, MID, fill=W) + line(x + 50, y - 80, x + 50, y - 50, BG, MID)


def draw():
    b = line(CX, 360, CX, 830, DIM, HAIR)
    # Two owners: each one points at the other, the box stays where it is.
    l, r = 125, 475
    b += line(95, GROUND, 505, GROUND, W, MID)
    b += fig(l, GROUND, "point", H, W) + fig(r, GROUND, "point", H, W, flip=True)
    b += box(250, GROUND)
    hl, hr = joints(l, GROUND, "point", H)["hand_front"], joints(r, GROUND, "point", H, True)["hand_front"]
    b += arrow(hl[0] + 14, hl[1] - 30, hr[0] - 6, hr[1] - 30, R, MID, dash=True)
    b += arrow(hr[0] - 14, hr[1] + 30, hl[0] + 6, hl[1] + 30, R, MID, dash=True)
    b += label(300, 400, "2 owners", R)
    b += label(300, 460, "day 9 · still here", MUTE)
    # One owner: the box is moving.
    b += line(575, GROUND, 985, GROUND, W, MID)
    j = joints(750, GROUND, "carry", H)
    b += fig(750, GROUND, "carry", H, G)
    b += box(j["hand_front"][0] - 12, j["hand_front"][1] + 36)
    b += label(780, 400, "1 owner", G)
    b += label(780, 460, "day 1 · gone", MUTE)
    return b
