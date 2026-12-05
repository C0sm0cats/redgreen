"""Most of a task's calendar time is spent in queues, not in work."""
from redgreen.draw import *

TITLE = "Most of it is waiting"
CAPTION = "Two days of work took three weeks to arrive."
THEME = "work"
ALT = ("A three-week calendar of 21 day squares. Two squares are solid green, labelled work; the other nineteen "
       "are dashed red outlines, labelled waiting.")


def draw():
    size, gap, left, top = 104, 22, 105, 250
    work = (2, 17)
    b = ""
    for i in range(21):
        x, y = left + (i % 7) * (size + gap), top + (i // 7) * (size + gap)
        if i in work:
            b += rect(x, y, size, size, G, MID, fill=G, r=6)
        else:
            b += rect(x, y, size, size, R, MID, dash=True, r=6)
    w = 7 * size + 6 * gap
    y = top + 3 * size + 2 * gap
    b += label(left, y + 78, "2 days work", G, anchor="start")
    b += label(left + w, y + 78, "19 days waiting", R, anchor="end")
    b += dim(left, y + 125, left + w, y + 125)
    b += label(left + w / 2, y + 185, "3 weeks", MUTE)
    return b
