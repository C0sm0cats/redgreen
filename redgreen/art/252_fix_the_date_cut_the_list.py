"""With a fixed date, a growing scope is paid for in quality unless something is cut."""
from redgreen.draw import *

TITLE = "Fix the date, cut the list"
CAPTION = "When the date holds and the list grows, quality gives."
THEME = "work"
ALT = ("Two rows between the same two date lines, May 1 and June 1. Top: six narrow dashed red tasks squeezed in, each only half filled. "
       "Bottom: four full-size solid green tasks fit, and two grey outlines sit outside the deadline, cut.")

LEFT, RIGHT = 120, 740


def draw():
    b = line(LEFT, 250, LEFT, 790, W, MID) + line(RIGHT, 250, RIGHT, 790, W, MID)
    b += label(LEFT, 230, "may 1", MUTE)
    b += label(RIGHT, 230, "jun 1", MUTE)
    span = RIGHT - LEFT
    # Red: six squeezed in.
    yr, h = 320, 150
    gap = 18
    w6 = (span - 7 * gap) / 6
    for i in range(6):
        x = LEFT + gap + i * (w6 + gap)
        b += rect(x, yr + h / 2, w6, h / 2, R, MID, fill=R)
        b += rect(x, yr, w6, h, R, MID, dash=True)
    b += label(LEFT + span / 2, yr + h + 52, "6 tasks, half done", R)
    # Green: four that fit, two cut.
    yg = 580
    w4 = (span - 5 * 16) / 4
    for i in range(4):
        b += rect(LEFT + 16 + i * (w4 + 16), yg, w4, h, G, MID, fill=G)
    b += label(LEFT + span / 2, yg + h + 52, "4 tasks, done", G)
    for x in (790, 900):
        b += rect(x, yg, 80, h, DIM, MID)
    b += label(885, yg + h + 52, "2 cut", MUTE)
    return b
