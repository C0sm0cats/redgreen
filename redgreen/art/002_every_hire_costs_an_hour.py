"""Each new person adds sync time to everyone's day: the day does not grow, the building time shrinks."""
from redgreen.draw import *

TITLE = "Every hire costs an hour"
CAPTION = "Nobody’s day gets longer when the team does."
THEME = "teams"
ALT = ("Two eight-hour day bars. Under four people: one dashed red one-hour sync cell, then a long solid green "
       "build block. Under eight people: five dashed red one-hour sync cells and a short green block.")

LEFT, RIGHT = 100, 980
HOUR = (RIGHT - LEFT) / 8
GAP, HIRES_GAP = 84, 30


def day(feet, people, sync):
    """A row: `people` figures standing on their eight-hour day, `sync` hours of it spent talking."""
    b = "".join(fig(LEFT + 30 + i * GAP + (HIRES_GAP if i >= 4 else 0), feet, "stand", 110) for i in range(people))
    b += label(RIGHT, feet - 40, f"{people} people", MUTE, anchor="end")
    top = feet + 25
    for i in range(sync):
        b += rect(LEFT + i * HOUR + 7, top, HOUR - 14, 70, R, MID, dash=True)
    split = LEFT + sync * HOUR
    b += rect(split + 7, top, RIGHT - split - 7, 70, G, MID, fill=G)
    b += label(LEFT, top + 120, f"{sync}h sync", R, anchor="start")
    b += label(RIGHT, top + 120, f"{8 - sync}h built", G, anchor="end")
    return b


def draw():
    return day(355, 4, 1) + day(660, 8, 5)
