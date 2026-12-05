"""Shared mess has no owner; give every item one and the mess goes away."""
from redgreen.draw import *

TITLE = "The shared sink"
CAPTION = "Twelve mugs in the sink, and each owner sees just one."
THEME = "teams"
ALT = ("Left: a sink piled with twelve red mug outlines. Right: a rack of twelve hooks in two rows, "
       "each under its own white name tag, each holding one solid green mug.")


def mug(x, y, w, h, color, dash=False, fill=None):
    """Mug with its bottom-left corner at (x, y), handle on the right."""
    return (rect(x, y - h, w, h, color, MID, fill=fill, r=5)
            + arc(x + w, y - h / 2, h * 0.22, 0, 180, color, MID if fill is None else HAIR + 1))


def draw():
    # The trap: everybody's mug, nobody's mug.
    b = line(84, 480, 486, 480, W, MID)
    b += poly([(95, 480), (122, 660), (448, 660), (475, 480)], W, MID)
    b += poly([(445, 480), (445, 340), (305, 340), (305, 365)], W, MID)
    mw, step = 42, 66
    for row, count in enumerate((5, 4, 3)):
        left = 285 - ((count - 1) * step + mw + 12) / 2
        for i in range(count):
            b += mug(left + i * step, 650 - row * 62, mw, 54, R)
    b += label(285, 740, "12 mugs, 0 washed", R)
    # What works: every mug has a hook with a name on it.
    for row, top in enumerate((290, 520)):
        b += line(530, top, 985, top, W, MID)
        for i in range(6):
            x = 556 + i * 76
            b += rect(x - 4, top - 34, 46, 22, W, HAIR, fill=W, r=3)
            b += poly([(x + 20, top), (x + 20, top + 44)], W, HAIR)
            b += mug(x, top + 112, 40, 62, G, fill=G)
    b += label(757, 740, "12 hooks, 12 names", G)
    return b
