"""Distance to work is paid in hours that never show on a payslip."""
from redgreen.draw import *

TITLE = "The commute is unpaid"
CAPTION = "Paid for 8 hours, away for 10: a 20% pay cut."
THEME = "work"
ALT = ("Two working days drawn as bars. Top: a white eight-hour block marked paid, with a dashed red one-hour "
       "block at each end. Bottom: the same white block with a thin solid green twenty-minute block at each end.")


HOUR, LEFT = 80, 100


def day(y, commute, color, dash):
    """One working day as a bar: commute, eight paid hours, commute."""
    h, c, work = 120, commute * HOUR, 8 * HOUR
    fill = None if dash else color
    b = rect(LEFT, y, c, h, color, MID, dash, fill=fill)
    b += rect(LEFT + c, y, work, h, W, MID, fill=W)
    b += rect(LEFT + c + work, y, c, h, color, MID, dash, fill=fill)
    return b


def draw():
    # the trap: an hour each way
    b = day(300, 1, R, True)
    b += label(LEFT + HOUR + 4 * HOUR, 270, "paid", MUTE, bg=False)
    b += label(500, 480, "10 h away · 8 h paid", R)
    # what works: twenty minutes each way
    b += day(580, 1 / 3, G, False)
    b += label(447, 760, "8 h 40 away · 8 h paid", G)
    return b
