"""Invention is mostly combination: two known things, brought close enough to overlap."""
import math

from redgreen.draw import *

TITLE = "New is two old things"
CAPTION = "Most inventions are introductions."
THEME = "creativity"
ALT = ("Left: a white wheel and, below it, a white suitcase, with a grey gap between them labelled millennia "
       "apart. White arrows lead from both to a large solid green suitcase on two wheels, rolling "
       "suitcase 1972.")


def wheel(cx, cy, r, color, w):
    """A spoked wheel."""
    b = circle(cx, cy, r, color, w) + dot(cx, cy, 12, color)
    for a in (0, 45, 90, 135):
        dx, dy = r * math.sin(math.radians(a)), r * math.cos(math.radians(a))
        b += line(cx - dx, cy - dy, cx + dx, cy + dy, color, HAIR)
    return b


def draw():
    # Two old things, kept apart.
    b = wheel(190, 330, 70, W, MID)
    b += rect(110, 560, 160, 190, W, MID, r=12) + rect(155, 530, 70, 30, W, MID, r=8)
    b += dim(190, 425, 190, 505, MUTE, HAIR, tick=18)
    b += label(222, 494, "millennia apart", MUTE, anchor="start")
    b += arrow(280, 330, 540, 430, W, MID)
    b += arrow(290, 655, 540, 570, W, MID)
    # Introduced: the new thing.
    b += line(530, 738, 985, 738, W, MID)
    b += rect(665, 240, 120, 50, G, BOLD, r=10)
    b += rect(590, 290, 270, 380, G, MID, fill=G, r=16)
    for x in (655, 795):
        b += circle(x, 700, 34, G, BOLD) + dot(x, 700, 12, BG)
    b += label(985, 812, "rolling suitcase · 1972", G, anchor="end")
    return b
