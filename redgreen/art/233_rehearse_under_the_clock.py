"""Practice without a time limit trains a pace the real test will not allow."""
from redgreen.draw import *

TITLE = "Rehearse under the clock"
CAPTION = "Untimed practice trains a pace the exam never allows."
THEME = "learning"
ALT = ("A time axis with a white 45-minute limit. Top: ten dashed red task bars end to end, the last four past the limit, "
       "a red cross. Bottom: ten shorter solid green bars that all end before the limit, a green tick.")

LEFT, LIMIT = 110, 600  # 45 minutes


def draw():
    b = line(LIMIT, 250, LIMIT, 800, W, BOLD)
    b += label(LIMIT, 232, "45 min", MUTE)
    # Top: practised without a clock, ten tasks at the old pace.
    y, h = 330, 60
    for i in range(10):
        b += rect(LEFT + i * 80 + 5, y, 70, h, R, MID, dash=True)
    b += cross(960, y + h / 2, 44, R, BOLD)
    b += label(LEFT, y - 30, "practised untimed", MUTE, anchor="start")
    b += label(LEFT, y + h + 56, "6 of 10 done", R, anchor="start")
    # Bottom: practised against the clock.
    y = 620
    for i in range(10):
        b += rect(LEFT + i * 48 + 4, y, 40, h, G, MID, fill=G)
    b += check(670, y + h / 2, 56, G, BOLD)
    b += label(LEFT, y - 30, "practised timed", MUTE, anchor="start")
    b += label(LEFT, y + h + 56, "10 of 10", G, anchor="start")
    return b
