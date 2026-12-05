"""A second pair of eyes on the hardest problem is cheaper than a lone day on it."""
from redgreen.draw import *

TITLE = "Two on the hard one"
CAPTION = "Stuck alone, eight hours. Stuck together, one."
THEME = "teams"
ALT = ("Two clock faces above two desks. Left: one person ponders a tangled line on a desk while a dashed red arc "
       "sweeps eight hours. Right: two people point at a straight green line on a desk; a solid green arc covers one hour.")


def clock(cx, cy, hours, color, dash):
    b = circle(cx, cy, 120, W, MID)
    for h in range(12):
        b += line(*_tick(cx, cy, h, 100), *_tick(cx, cy, h, 112), MUTE, HAIR)
    b += arc(cx, cy, 155, 0, hours * 30, color, BOLD, dash)
    return b


def _tick(cx, cy, h, r):
    import math
    a = math.radians(h * 30)
    return cx + r * math.sin(a), cy - r * math.cos(a)


def desk(x0, x1, y):
    return line(x0, y, x1, y, W, MID) + line(x0 + 20, y, x0 + 20, y + 90, W, MID) + line(x1 - 20, y, x1 - 20, y + 90, W, MID)


def knot(cx, cy):
    """A tangled problem: one loop-and-scribble line, about 90 x 60."""
    d = (f"M{cx - 50} {cy + 20} C{cx - 10} {cy - 60} {cx + 40} {cy + 40} {cx} {cy + 24} "
         f"C{cx - 40} {cy + 8} {cx + 10} {cy - 50} {cx + 30} {cy - 10} "
         f"C{cx + 44} {cy + 18} {cx + 20} {cy + 34} {cx + 50} {cy + 28}")
    return path(d, W, MID)


def draw():
    y = 740
    b = clock(290, 400, 8, R, True)
    b += label(290, 418, "8 h", R, size=48)
    b += desk(240, 460, y)
    b += group(knot(0, 0), 350, y - 52, scale=1.4)
    b += fig(180, 840, "think", 190)
    b += clock(750, 400, 1, G, False)
    b += label(750, 418, "1 h", G, size=48)
    b += desk(650, 850, y)
    b += line(690, y - 36, 810, y - 36, G, BOLD)
    b += fig(590, 840, "point", 190)
    b += fig(910, 840, "point", 190, flip=True)
    return b
