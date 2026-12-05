"""Work is safest when two people hold it at once, not when one lets go and the other has not caught it."""
from redgreen.draw import *

TITLE = "Work dies in the handoff"
CAPTION = "Nobody owns the gap between two jobs."
THEME = "work"
ALT = ("Top: two ledges with a gap between them. A solid red box falls into the gap along a dashed red arc while one "
       "figure on each ledge walks away. Bottom: the same gap, two figures leaning in to hold one green box over it.")

H = 180


def ledges(y, depth):
    return (poly([(X0 + 5, y), (440, y), (440, y + depth)], W, MID)
            + poly([(600, y + depth), (600, y), (X1 - 5, y)], W, MID))


def draw():
    # The trap: each side walks away and the work falls between them.
    top = 420
    b = ledges(top, 110)
    b += fig(250, top, "walk", H, W, flip=True)
    b += fig(790, top, "walk", H, W)
    b += path(f"M440 {top - 80} Q510 {top - 110} 520 {top - 8}", R, MID, dash=True)
    b += group(rect(-40, -40, 80, 80, R, MID, fill=R) + line(-40, -4, 40, -4, BG, HAIR), 520, top + 44, rotate=20)
    b += label(520, top + 160, "no owner", R)
    # What works: for a moment, both of them hold it.
    low = 790
    b += ledges(low, 55)
    b += fig(392, low, "push", H, W)
    b += fig(648, low, "push", H, W, flip=True)
    hy = joints(392, low, "push", H)["hand_front"][1]
    b += rect(458, hy - 14, 124, 84, G, MID, fill=G)
    b += line(458, hy + 22, 582, hy + 22, BG, HAIR)
    b += label(X0, low + 54, "held until taken", G, anchor="start")
    return b
