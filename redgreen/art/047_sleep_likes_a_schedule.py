"""The body keeps time: the same hours of sleep at a different hour each night do not rest you."""
from redgreen.draw import *

TITLE = "Sleep likes a schedule"
CAPTION = "Seven hours at shifting hours is jet lag with no trip."
THEME = "health"
ALT = ("Two sets of seven equal bars, one per night. Left: dashed red bars, each starting at a different hour "
       "either side of a midnight guide. Right: solid green bars, all starting at the same hour and aligned.")

LEN = 280            # seven hours, 40 px an hour
TOP, PITCH = 300, 62  # one bar per night
LEFT_MID, RIGHT_MID = 230, 720  # midnight on each panel
SHIFTS = (-60, 70, -10, 100, -95, 30, -40)  # bedtime, px from midnight: 22:30, 01:45, ...


def draw():
    b = ""
    for mx in (LEFT_MID, RIGHT_MID):
        b += line(mx, 260, mx, TOP + 6 * PITCH + 30, MUTE, HAIR)
        b += label(mx, 240, "00:00", MUTE, bg=False)
    # The trap: the full seven hours, starting whenever the evening ended.
    for i, s in enumerate(SHIFTS):
        x = LEFT_MID + s
        b += line(x, TOP + i * PITCH, x + LEN, TOP + i * PITCH, R, BOLD, dash=True)
    # What works: the same seven hours, at the same hour.
    for i in range(7):
        b += line(RIGHT_MID - 40, TOP + i * PITCH, RIGHT_MID - 40 + LEN, TOP + i * PITCH, G, BOLD)
    b += label(LEFT_MID + 140, 790, "7 h, a different hour", R)
    b += label(RIGHT_MID + 100, 790, "7 h, the same hour", G)
    return b
