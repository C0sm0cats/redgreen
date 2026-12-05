"""Time at the instrument is not practice; the reps inside it are."""
from redgreen.draw import *

TITLE = "Count reps, not hours"
CAPTION = "Two hours at the piano can hold three real reps."
THEME = "learning"
ALT = ("Two practice bars on one time axis. Top: a long dashed red bar of two hours holding only three thin green "
       "rep blocks. Bottom: a short bar of thirty minutes packed edge to edge with solid green rep blocks.")


def reps(x, y, count, h, step):
    return "".join(rect(x + i * step, y, 14, h, G, HAIR, fill=G, r=3) for i in range(count))


def draw():
    left, right = 110, 970
    per_min = (right - left) / 120
    b = line(left, 290, right, 290, MUTE, HAIR)
    for m, t in ((0, "0"), (30, "30 min"), (120, "2 h")):
        x = left + m * per_min
        b += line(x, 276, x, 304, MUTE, HAIR)
        b += label(x, 260, t, MUTE, anchor="start" if m == 0 else "end" if m == 120 else "middle", bg=False)
    # The trap: two hours on the stool, three reps in it.
    top, h = 330, 170
    b += rect(left, top, right - left, h, R, MID, dash=True)
    for x in (230, 520, 790):
        b += rect(x, top + 24, 14, h - 48, G, HAIR, fill=G, r=3)
    b += label(left, top + h + 58, "2 h played", R, anchor="start")
    b += label(right, top + h + 58, "3 reps", MUTE, anchor="end")
    # What works: thirty minutes, nothing but reps.
    top2 = 610
    w2 = 30 * per_min
    b += rect(left, top2, w2, h, G, MID)
    b += reps(left + 16, top2 + 24, 10, h - 48, (w2 - 46) / 9)
    b += label(left + w2 + 40, top2 + h / 2 - 16, "30 min practised", G, anchor="start")
    b += label(left + w2 + 40, top2 + h / 2 + 40, "10 reps", MUTE, anchor="start")
    return b
