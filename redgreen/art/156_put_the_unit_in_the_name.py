"""A bare number in a config leaves the unit to whoever reads it next."""
import math
from redgreen.draw import *

TITLE = "Put the unit in the name"
CAPTION = "TIMEOUT 30: seconds or ms? Production picked."
THEME = "engineering"
ALT = ("Top: a dashed red config tag, timeout 30, with arrows to two clocks, one at 30 ms, one at 30 s. "
       "Bottom: a solid green tag, timeout_s 30, with one arrow to one clock at 30 s and a tick.")


def clock(x, y, hand):
    """A stopwatch dial; `hand` in degrees clockwise from 12."""
    b = circle(x, y, 66, W, MID) + line(x, y - 66, x, y - 84, W, MID) + line(x - 16, y - 86, x + 16, y - 86, W, MID)
    b += arc(x, y, 50, 0, max(hand, 0.01), MUTE, HAIR) if hand > 1 else ""
    a = math.radians(hand)
    return b + line(x, y, x + 46 * math.sin(a), y - 46 * math.cos(a), W, MID) + dot(x, y, 8, W)


def draw():
    c1, c2 = 640, 880
    # The trap: a number with no unit, read two ways.
    y = 340
    b = rect(95, y - 50, 350, 100, R, MID, True, r=12)
    b += label(270, y + 11, "timeout 30", R, bg=False)
    b += arrow(455, y, c1 - 82, y, R, MID, True)
    b += arrow(455, y - 30, c2 - 40, y - 92, R, MID, True, bend=-40)
    b += clock(c1, y, 0.2) + clock(c2, y, 180)
    b += label(c1, y + 120, "30 ms", MUTE)
    b += label(c2, y + 120, "30 s", MUTE)
    # What works: the unit is part of the name.
    y = 660
    b += rect(95, y - 50, 350, 100, G, MID, r=12)
    b += label(270, y + 11, "timeout_s 30", G, bg=False)
    b += arrow(455, y, c2 - 82, y, G, MID)
    b += clock(c2, y, 180)
    b += label(c2, y + 120, "30 s", MUTE)
    b += check(c1, y + 90, 60)
    return b
