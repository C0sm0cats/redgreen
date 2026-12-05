"""Small jobs scattered across a day break every long stretch; batched, they cost one restart."""
from redgreen.draw import *

TITLE = "Do small tasks together"
CAPTION = "Twenty small jobs over a day cost twenty restarts."
THEME = "work"
ALT = ("Two day bars from 9:00 to 17:00. Top: twenty red slivers scattered across the day chop it into "
       "short pieces, labelled 20 restarts. Bottom: the twenty jobs packed into one block at 16:00, the rest "
       "of the day one solid green block, labelled 7 h unbroken.")

SLIVERS = (0.03, 0.08, 0.11, 0.17, 0.22, 0.26, 0.31, 0.37, 0.40, 0.46,
           0.51, 0.55, 0.60, 0.64, 0.70, 0.73, 0.79, 0.84, 0.89, 0.95)


def draw():
    x0, x1, hh = 120, 960, 140
    hour = (x1 - x0) / 8
    # The trap: the jobs land wherever they arrive.
    top = 310
    b = rect(x0, top, x1 - x0, hh, W, MID)
    for f in SLIVERS:
        x = x0 + 10 + f * (x1 - x0 - 20)
        b += line(x, top + 14, x, top + hh - 14, R, MID)
    b += label(x0, top - 30, "20 restarts", R, anchor="start")
    # What works: one block of small jobs at the end of the day.
    low = 600
    b += rect(x0, low, x1 - x0, hh, W, MID)
    b += rect(x0 + 14, low + 14, 7 * hour - 28, hh - 28, G, MID, fill=G)
    b += rect(x0 + 7 * hour + 10, low + 14, hour - 24, hh - 28, W, MID)
    b += label(x0 + 7.5 * hour, low + hh + 45, "20 jobs", MUTE)
    b += label(x0, low - 30, "7 h unbroken", G, anchor="start")
    b += line(x0 + 7 * hour, low - 16, x0 + 7 * hour, low - 4, MUTE, HAIR)
    b += label(x0 + 7 * hour, low - 30, "16:00", MUTE)
    b += label(x0, 838, "9:00", MUTE, anchor="start", bg=False)
    b += label(x1, 838, "17:00", MUTE, anchor="end", bg=False)
    return b
