"""Morning daylight sets the body clock: a day spent indoors pushes sleep later that night."""
from redgreen.draw import *

TITLE = "Daylight before ten"
CAPTION = "Tonight’s sleep is set by this morning’s light."
THEME = "health"
ALT = ("Two day timelines from 07:00. Top: the morning slot is an empty dashed red box marked indoors, and a "
       "dashed red moon at 01:00. Bottom: a solid green block marked daylight fills 08:00 to 10:00, a green moon at 23:00.")

XA, PH = 130, (840 - 130) / 18  # x of 07:00, px per hour: 01:00 lands at x 840


def hx(h):
    return XA + (h - 7) * PH


def moon(cx, cy, color, dash=False, fill=None):
    r, k = 42, 1.3
    return path(f"M{cx} {cy - r} A{r} {r} 0 1 0 {cx} {cy + r} A{n(r * k)} {n(r * k)} 0 0 1 {cx} {cy - r}Z",
                color, MID, dash, fill)


def draw():
    y1, y2, bh = 360, 600, 70
    b = ""
    for h, t in ((7, "07:00"), (10, "10:00")):
        b += line(hx(h), y1 + bh + 10, hx(h), y2 - 10, DIM, HAIR)
        b += line(hx(h), y2 + bh + 10, hx(h), 780, DIM, HAIR)
        b += label(hx(h), 826, t, MUTE)
    # Top: indoors all morning, asleep at one.
    b += rect(hx(7), y1, hx(25) - hx(7), bh, W, MID)
    b += rect(hx(8), y1 + 12, hx(10) - hx(8), 46, R, MID, dash=True)
    b += label(hx(8), y1 - 30, "indoors", R, anchor="start")
    b += label(hx(25), y1 - 30, "asleep 01:00", R, anchor="end")
    b += moon(hx(25) + 64, y1 + 35, R, dash=True)
    # Bottom: daylight early, asleep at eleven.
    b += rect(hx(7), y2, hx(23) - hx(7), bh, W, MID)
    b += rect(hx(8), y2 + 12, hx(10) - hx(8), 46, G, MID, fill=G)
    b += label(hx(8), y2 - 30, "daylight", G, anchor="start")
    b += label(hx(23), y2 - 30, "asleep 23:00", G, anchor="end")
    b += moon(hx(23) + 64, y2 + 35, G, fill=G)
    return b
