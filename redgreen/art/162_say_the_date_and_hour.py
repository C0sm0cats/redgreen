"""A vague deadline is two deadlines, one per person."""
from redgreen.draw import *

TITLE = "Say the date and hour"
CAPTION = "‘End of week’ meant Friday to them, Sunday to you."
THEME = "work"
ALT = ("A week timeline from Monday to Sunday. Two dashed red markers, at the end of Friday and the end of "
       "Sunday, share one label: end of week. Below, two figures point at one solid green pin: Friday 12:00.")

LEFT, DAY, AXIS = 120, 120, 500


def x(d):
    return LEFT + d * DAY


def draw():
    b = line(x(0), AXIS, x(7), AXIS, W, MID)
    b += "".join(line(x(d), AXIS - 14, x(d), AXIS + 14, MUTE, HAIR) for d in range(8))
    b += label(x(.5), AXIS + 60, "mon", MUTE, bg=False) + label(x(6.5), AXIS + 60, "sun", MUTE, bg=False)
    # the trap: one phrase, two deadlines
    for d in (5, 7):
        b += line(x(d), 300, x(d), AXIS - 40, R, BOLD, dash=True)
    b += label(x(6), 262, "end of week?", R)
    # what works: one pin, both people pointing at it
    pin = x(4.5)
    b += line(pin, AXIS, pin, 660, G, BOLD) + dot(pin, 672, 22, G)
    b += label(pin, 770, "fri 12:00", G)
    b += fig(pin - 230, 840, "point", 200)
    b += fig(pin + 230, 840, "point", 200, flip=True)
    return b
