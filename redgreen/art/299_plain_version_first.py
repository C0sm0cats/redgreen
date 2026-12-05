"""Build the plain version before decorating: ornament can hide that the core does not work."""
from redgreen.draw import *

TITLE = "Plain version first"
CAPTION = "Plain, the wobble shows on day one."
THEME = "creativity"
ALT = ("Left: a table under a dashed red tablecloth; beneath it one leg stops short of the floor, "
       "labelled short leg. Right: a bare solid green table, both legs on the floor, and a tick.")

TOP, FLOOR = 400, 780


def draw():
    b = line(90, FLOOR, 990, FLOOR, MUTE, HAIR)
    # The trap: dressed up, the short leg is out of sight.
    b += line(110, TOP, 400, TOP, W, BOLD)
    b += line(130, TOP, 130, FLOOR, W, BOLD) + line(380, TOP, 380, FLOOR - 40, W, BOLD)
    b += poly([(100, TOP - 10), (410, TOP - 10), (425, FLOOR - 10), (85, FLOOR - 10)], R, MID, dash=True, close=True)
    b += label(356, FLOOR - 34, "short leg", MUTE, anchor="end")
    b += label(255, 838, "decorated", R)
    # What works: bare, so the leg gets fixed in the first week.
    b += line(680, TOP, 980, TOP, G, BOLD)
    b += line(705, TOP, 705, FLOOR, G, BOLD) + line(955, TOP, 955, FLOOR, G, BOLD)
    b += check(830, 300, 70, G)
    b += label(830, 838, "fixed in week 1", G)
    return b
