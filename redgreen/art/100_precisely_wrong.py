"""Precision is not accuracy: an estimate to three decimals can still miss by weeks."""
from redgreen.draw import *

TITLE = "Precisely wrong"
CAPTION = "Three decimals on a guess is still a guess."
THEME = "thinking"
ALT = ("A timeline in days. A dashed red pin marks an exact estimate of 38.214 days and ends in a cross. "
       "A solid green bracket spans 45 to 70 days, and the white ship flag stands under it, at day 60.")

AXIS, LEFT, RIGHT = 700, 100, 980
DAY = (RIGHT - LEFT) / 80


def x(d):
    return LEFT + d * DAY


def draw():
    b = line(LEFT, AXIS, RIGHT, AXIS, W, MID)
    b += "".join(line(x(d), AXIS, x(d), AXIS + 18, MUTE, HAIR) for d in range(0, 81, 10))
    b += label(LEFT, AXIS + 70, "day 0", MUTE, anchor="start")
    # the trap: a pinpoint estimate
    b += line(x(38.214), 330, x(38.214), AXIS - 40, R, BOLD, dash=True) + cross(x(38.214), AXIS, 44, R)
    b += label(x(38.214), 292, "38.214 days", R)
    # what works: a range that holds the truth
    b += line(x(45), 520, x(70), 520, G, BOLD) + line(x(45), 520, x(45), 560, G, BOLD) + line(x(70), 520, x(70), 560, G, BOLD)
    b += label(x(57.5), 478, "45 to 70 days", G)
    b += flag(x(60), AXIS, 110)
    b += label(x(60), AXIS + 70, "shipped · day 60", W)
    return b
