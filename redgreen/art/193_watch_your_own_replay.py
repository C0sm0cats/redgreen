"""Memory edits your own performance; a recording does not."""
from redgreen.draw import *

TITLE = "Watch your own replay"
CAPTION = "You remember the match you meant to play."
THEME = "learning"
ALT = ("A football pitch seen from above. A clean dashed red arc runs from one end into the goal, labelled "
       "remembered. A wandering solid green line from the same start, labelled recorded, swerves three "
       "times before the goal, each swerve circled: 3 lost balls.")


def draw():
    x0, y0, x1, y1 = 100, 250, 980, 820
    b = rect(x0, y0, x1 - x0, y1 - y0, W, MID)
    b += line(CX, y0, CX, y1, W, HAIR)
    b += rect(x1 - 110, 420, 110, 230, W, HAIR) + rect(x0, 420, 110, 230, W, HAIR)
    # The trap: the run as remembered.
    b += path("M170 535 Q545 330 925 535", R, BOLD, dash=True)
    b += label(545, 330, "remembered", R)
    # What works: the run as recorded, mistakes and all.
    d = ("M170 535 C240 640 300 760 360 690 C420 620 440 560 500 640 C560 720 620 780 690 700 "
         "C760 620 840 600 925 535")
    b += path(d, G, BOLD)
    for cx, cy in ((323, 711), (450, 602), (623, 738)):
        b += circle(cx, cy, 44, W, HAIR)
    b += label(250, 790, "recorded", G, anchor="start")
    b += label(810, 790, "3 lost balls", MUTE)
    return b
