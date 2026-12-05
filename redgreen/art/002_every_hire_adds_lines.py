"""Each new person adds meeting lines to everyone's calendar: the day does not grow, the building time shrinks."""
from redgreen.draw import *

TITLE = "Every hire adds lines"
CAPTION = "Nobody's day gets longer when the team does."
THEME = "teams"
ALT = ("Two eight-hour day bars. Under four people: a short dashed red sync block, then a long solid green "
       "build block. Under eight people: a long dashed red sync block and a short green one.")

LEFT, RIGHT = 100, 980
HOUR = (RIGHT - LEFT) / 8


def day(feet, people, sync, gap):
    """A row: `people` figures standing on their eight-hour day, `sync` hours of it spent talking."""
    b = "".join(fig(LEFT + 30 + i * gap, feet, "stand", 110) for i in range(people))
    b += label(LEFT + 30 + (people - 1) * gap + 50, feet - 40, f"{people} people", MUTE, anchor="start")
    top, split = feet + 25, LEFT + sync * HOUR
    b += rect(LEFT, top, split - LEFT - 6, 70, R, MID, dash=True)
    b += rect(split + 6, top, RIGHT - split - 6, 70, G, MID, fill=G)
    b += label(LEFT, top + 120, f"{sync}h sync", R, anchor="start")
    b += label(RIGHT, top + 120, f"{8 - sync}h built", G, anchor="end")
    return b


def draw():
    return day(320, 4, 1, 52) + day(625, 8, 5, 52)
