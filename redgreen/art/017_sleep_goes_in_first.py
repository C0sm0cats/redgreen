"""Sleep that gets whatever time is left over never gets enough."""
from redgreen.draw import *

TITLE = "Sleep goes in first"
CAPTION = "Schedule it first. What is left is never eight hours."
THEME = "health"
ALT = ("Two 24-hour bars. Top: white blocks of the day fill the bar first and sleep is a thin dashed red "
       "sliver at the end, 5 hours. Bottom: an 8-hour solid green sleep block comes first and the day fits "
       "in the rest.")

LEFT, RIGHT = 90, 990
HOUR = (RIGHT - LEFT) / 24
BAR = 120
GAP = 10


def bar(y, blocks):
    """blocks: [(hours, kind)], kind in 'day', 'sleep_r', 'sleep_g'. Laid left to right."""
    s, x = "", LEFT
    for hours, kind in blocks:
        w = hours * HOUR - GAP
        if kind == "day":
            s += rect(x, y, w, BAR, W, MID, r=6)
        elif kind == "sleep_r":
            s += rect(x, y, w, BAR, R, MID, dash=True, r=6)
        else:
            s += rect(x, y, w, BAR, G, MID, fill=G, r=6)
        x += hours * HOUR
    return s


def draw():
    top, bottom = 280, 600
    b = label(LEFT, top - 34, "day first", R, anchor="start")
    b += bar(top, [(9, "day"), (2, "day"), (3, "day"), (2, "day"), (3, "day"), (5, "sleep_r")])
    b += label(RIGHT - 2.5 * HOUR - GAP / 2, top + BAR / 2 + 11, "5 h", R)
    need = RIGHT - 8 * HOUR + GAP / 2
    b += dim(need, top + BAR + 34, RIGHT - GAP, top + BAR + 34, MUTE, HAIR)
    b += label((need + RIGHT - GAP) / 2, top + BAR + 90, "8 h needed", MUTE)
    b += label(LEFT, bottom - 34, "sleep first", G, anchor="start")
    b += bar(bottom, [(8, "sleep_g"), (9, "day"), (2, "day"), (3, "day"), (2, "day")])
    b += label(LEFT + 4 * HOUR - GAP / 2, bottom + BAR / 2 + 11, "8 h", BG, bg=False)
    b += dim(LEFT, bottom + BAR + 34, RIGHT - GAP, bottom + BAR + 34, MUTE, HAIR)
    b += label(CX, bottom + BAR + 90, "24 h", MUTE)
    return b
