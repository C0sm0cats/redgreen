"""A task without a date never competes with the tasks that have one."""
from redgreen.draw import *

TITLE = "Later is not a day"
CAPTION = "Eight things filed under later. One got a Thursday."
THEME = "life"
ALT = ("A week planner with seven columns, Monday to Sunday. One solid green card sits in the Thursday column. "
       "Beside the planner, a leaning pile of eight dashed red cards labelled later.")

GX, COL = 90, 80
TOP, BOTTOM = 300, 820
DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")


def draw():
    # The week: seven columns, nothing in them but one dated card.
    b = rect(GX, TOP, 7 * COL, BOTTOM - TOP, W, MID)
    for i, day in enumerate(DAYS):
        x = GX + i * COL
        if i:
            b += line(x, TOP, x, BOTTOM, MUTE, HAIR)
        b += label(x + COL / 2, 268, day, G if day == "thu" else MUTE, size=28)
    tx = GX + 3 * COL
    b += rect(tx + 12, 440, COL - 24, 110, G, MID, fill=G)
    # The pile: eight undated cards, each a little further off true.
    for i in range(8):
        cy = 798 - i * 58
        cx = 815 + 1.5 * i * i
        b += group(rect(-90, -18, 180, 36, R, MID, dash=True, fill=BG), cx, cy, rotate=1.2 * i)
    b += label(855, 330, "later", R)
    return b
