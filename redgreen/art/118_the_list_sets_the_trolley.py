"""Shops put what they most want sold at eye level; a list decides before the shelf can."""
from redgreen.draw import *

TITLE = "The list sets the trolley"
CAPTION = "Without a list, the shelf at eye level does the shopping."
THEME = "money"
ALT = ("A supermarket shelf on three levels. A dashed red arrow runs from the eye-level shelf into a dashed red trolley "
       "holding five items under a heap of nine more. Beside it, a solid green trolley holds five items next to a list of five ticked lines.")

SHELVES = (320, 430, 540)


def trolley(x, color, dash):
    """A trolley whose basket spans x .. x + 250, handle on the right, wheels on the floor."""
    b = poly([(x, 650), (x + 20, 770), (x + 230, 770), (x + 250, 650)], color, BOLD, dash=dash, close=True)
    b += line(x + 250, 650, x + 292, 636, W, MID)
    b += line(x + 20, 770, x + 20, 800, W, MID) + line(x + 230, 770, x + 230, 800, W, MID)
    return b + circle(x + 20, 815, 13, W, MID) + circle(x + 230, 815, 13, W, MID)


def draw():
    # the shelf unit
    b = line(330, 220, 330, SHELVES[-1], W, MID) + line(970, 220, 970, SHELVES[-1], W, MID)
    for y in SHELVES:
        b += line(330, y, 970, y, W, MID)
    for k, y in enumerate(SHELVES):
        for i in range(8):
            h = (50, 80, 60)[k] - (i % 3) * 8
            b += rect(350 + i * 78, y - h - 4, 56, h, MUTE if k != 1 else W, HAIR)
    b += label(310, 380, "eye level", MUTE, anchor="end")
    # the trap: the shelf fills the trolley
    b += trolley(100, R, True)
    heap = [(i, 0) for i in range(4)] + [(i + 0.5, 1) for i in range(3)] + [(i + 1, 2) for i in range(2)]
    b += "".join(rect(112 + c * 58, 592 - r * 58, 52, 52, W, HAIR) for c, r in heap)
    b += "".join(rect(130 + i * 40, 702, 32, 56, W, HAIR) for i in range(5))
    b += arrow(378, 388, 296, 474, R, MID, dash=True, bend=-6)
    b += label(195, 446, "14 items", R)
    # what works: the list fills it
    b += trolley(560, G, False)
    b += "".join(rect(590 + i * 40, 702, 32, 56, W, HAIR) for i in range(5))
    lx, ly = 885, 640
    b += rect(lx, ly, 95, 190, W, MID)
    b += "".join(check(lx + 25, ly + 32 + i * 34, 24, G, HAIR) + line(lx + 48, ly + 32 + i * 34, lx + 78, ly + 32 + i * 34, W, HAIR)
                 for i in range(5))
    b += label(lx + 47, 610, "5 of 5", G)
    return b
