"""The value of a fix is in finding where it goes, not in typing it."""
from redgreen.draw import *

TITLE = "The one-line fix"
CAPTION = "You are paying for the search, not the line."
THEME = "work"
ALT = ("A long white path wanders across the frame through four dashed red dead ends marked with crosses, "
       "and finally reaches one short green line: the fix.")

SEARCH = [(100, 290), (420, 290), (420, 450), (200, 450), (200, 640), (380, 640), (380, 545), (600, 545),
          (600, 290), (860, 290), (860, 450), (730, 450), (730, 700), (520, 700), (520, 800), (850, 800)]
DEAD_ENDS = [((420, 290), (510, 290)), ((200, 640), (200, 750)), ((860, 450), (860, 590)), ((520, 700), (425, 700))]


def draw():
    b = ""
    for (x1, y1), (x2, y2) in DEAD_ENDS:
        b += line(x1, y1, x2, y2, R, MID, dash=True) + cross(x2, y2, 34, R, MID)
    b += poly(SEARCH, W, MID)
    b += dot(100, 290, 15, W)
    b += line(850, 800, 985, 800, G, 16)
    b += label(100, 372, "3 days looking", MUTE, anchor="start")
    b += label(990, 752, "1 line changed", G, anchor="end")
    return b
