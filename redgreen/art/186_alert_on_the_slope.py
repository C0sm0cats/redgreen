"""A threshold alert fires when it is too late; an alert on the trend fires while there is time."""
from redgreen.draw import *

TITLE = "Alert on the slope"
CAPTION = "The slope knew five weeks before the alarm."
THEME = "engineering"
ALT = ("A chart of disk usage climbing in a straight white line over seven weeks. A dashed red line at 100% "
       "meets it on the last day, marked with a red cross. Five weeks earlier, a solid green marker on the "
       "line is labelled full in 35 days.")


def draw():
    x0, x1, base, top = 150, 940, 780, 300
    x = lambda day: x0 + (x1 - x0) * day / 49
    y = lambda pct: base - (base - top) * pct / 100
    b = poly([(x0, 230), (x0, base), (980, base)], MUTE, HAIR)
    b += label(170, 240, "disk used", MUTE, anchor="start", bg=False)
    for week in range(1, 8):
        b += line(x(7 * week), base, x(7 * week), base + 14, MUTE, HAIR)
    b += label(980, 830, "7 weeks", MUTE, anchor="end", bg=False)
    # Usage: 2% a day.
    b += line(x0, y(2), x(49), y(100), W, BOLD)
    # The trap: the alarm at 100% rings the day it is full.
    b += line(x0, y(100), 970, y(100), R, MID, dash=True)
    b += label(x0 + 30, y(100) + 55, "alert at 100%", R, anchor="start")
    b += cross(x(49), y(100), 64, R)
    # What works: the slope says "full in 35 days" in week two.
    b += line(x(14), base, x(14), y(30) + 30, G, MID)
    b += dot(x(14), y(28), 18, G)
    b += label(x(14) + 30, y(28) + 60, "full in 35 days", G, anchor="start")
    return b
