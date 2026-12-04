"""Work is safest when two people hold it at once, not when one lets go and the other has not caught it."""
from redgreen.draw import *

TITLE = "Work dies in the handoff"
CAPTION = "Nobody owns the gap between two jobs."
THEME = "work"
ALT = ("Top: two ledges with a gap between them. A box falls into the gap along a dashed red arc while one "
       "figure on each ledge walks away. Bottom: the same gap, two figures leaning in to hold one green box over it.")

H = 180


def box(x, y, s=58, color=W, dash=False):
    """A parcel with its bottom centre on (x, y)."""
    return rect(x - s / 2, y - s, s, s, color, MID, dash) + line(x - s / 2, y - s * 0.55, x + s / 2, y - s * 0.55, color, HAIR)


def ledges(y, depth):
    return (poly([(X0 + 5, y), (440, y), (440, y + depth)], W, MID)
            + poly([(600, y + depth), (600, y), (X1 - 5, y)], W, MID))


def draw():
    # The trap: each side walks away and the work falls between them.
    top = 420
    b = ledges(top, 110)
    b += fig(250, top, "walk", H, W, flip=True)
    b += fig(790, top, "walk", H, W)
    b += path(f"M440 {top - 70} Q505 {top - 95} 518 {top + 5}", R, MID, dash=True)
    b += group(box(0, 29, color=R), 520, top + 48, rotate=25)
    b += label(X0, top + 54, "no owner", R, anchor="start")
    # What works: for a moment, both of them hold it.
    low = 790
    b += ledges(low, 55)
    b += fig(392, low, "push", H, W)
    b += fig(648, low, "push", H, W, flip=True)
    hy = joints(392, low, "push", H)["hand_front"][1]
    b += rect(458, hy - 14, 124, 84, G, MID, fill=G)
    b += line(458, hy + 22, 582, hy + 22, BG, HAIR)
    b += label(X0, low + 54, "both holding", G, anchor="start")
    return b
