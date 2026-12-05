"""Sleep consolidates practice: stopping is part of learning."""
from redgreen.draw import *

TITLE = "Practise, then sleep"
CAPTION = "The piece you fumbled at 22:00 plays cleaner at 8:00."
THEME = "learning"
ALT = ("Two rows of skill bars. Top: practice bars rise, then keep going past midnight as dashed red bars "
       "that sag. Bottom: practice stops at 22:00, a thin grey night outline follows, then a "
       "green 8:00 bar stands taller.")

BW, STEP, LEFT = 64, 96, 110


def bars(base, heights, color=W, dash=False, start=0):
    return "".join(rect(LEFT + (start + i) * STEP, base - h, BW, h, color, MID, dash, fill=None if dash else color)
                   for i, h in enumerate(heights))


def draw():
    rise = (70, 105, 135, 160)
    # the trap: practice past midnight
    top = 440
    b = bars(top, rise) + bars(top, (150, 130, 110, 90), R, True, 4)
    b += label(LEFT + 6 * STEP - (STEP - BW) / 2, top + 58, "past midnight", R)
    # what works: stop, sleep, wake better
    bot = 780
    b += bars(bot, rise)
    b += label(LEFT + 3 * STEP + BW / 2, bot + 58, "22:00", MUTE)
    sx, sw = LEFT + 4 * STEP, 3 * STEP + BW
    b += rect(sx + 14, bot - 130, sw - 28, 130, DIM, HAIR)
    b += label(sx + sw / 2, bot - 54, "sleep", MUTE)
    b += line(LEFT + 3 * STEP + BW, bot - 160, LEFT + 8 * STEP, bot - 160, MUTE, HAIR)
    gx = LEFT + 8 * STEP
    b += rect(gx, bot - 230, BW, 230, G, MID, fill=G)
    b += label(gx + BW / 2, bot + 58, "8:00", G)
    return b
