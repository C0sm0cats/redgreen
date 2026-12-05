"""Chained measurements carry each error into the next; a single datum does not."""
from redgreen.draw import *

TITLE = "Measure from one edge"
CAPTION = "Measure from the last mark and the errors add up."
THEME = "craft"
ALT = ("Two planks with five marks each. Top: dashed red measurements chained from mark to mark, "
       "the last mark 6 mm past its target. Bottom: solid green measurements all start from the left end, "
       "every mark within 1 mm.")

LEFT, RIGHT = 110, 970
STEP = 160


def plank(y):
    return rect(LEFT, y, RIGHT - LEFT, 70, W, MID) + "".join(
        line(LEFT + STEP * i, y - 14, LEFT + STEP * i, y + 84, DIM, HAIR) for i in range(1, 6))


def draw():
    # the trap: each mark measured from the one before, the error drifts
    top = 300
    b = plank(top)
    drift = [0, 6, 13, 21, 30]
    marks = [LEFT + STEP * (i + 1) + drift[i] for i in range(5)]
    prev = LEFT
    for i, x in enumerate(marks):
        b += line(x, top, x, top + 70, R, BOLD)
        b += dim(prev + 6, top - 40, x - 6, top - 40, R, HAIR, tick=10, dash=True)
        prev = x
    b += label(LEFT, top + 130, "mark to mark", R, anchor="start")
    b += label(marks[-1], top + 130, "+6 mm", R)
    # what works: every mark from the zero end
    bot = 670
    b += plank(bot)
    for i in range(5):
        x = LEFT + STEP * (i + 1)
        b += line(x, bot, x, bot + 70, G, BOLD)
        y = bot - 30 - i * 26
        b += line(LEFT, y, x, y, G, HAIR) + line(x, y - 8, x, y + 8, G, HAIR)
    b += line(LEFT, bot - 150, LEFT, bot, G, MID)
    b += label(LEFT, bot + 125, "from zero", G, anchor="start")
    b += label(LEFT + STEP * 5, bot + 125, "±1 mm", G)
    return b
