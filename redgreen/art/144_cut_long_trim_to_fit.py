"""Err on the side you can still correct."""
from redgreen.draw import *

TITLE = "Cut long, trim to fit"
CAPTION = "Too long is one more cut. Too short is a new plank."
THEME = "craft"
ALT = ("Two planks between the same two walls. Top: the plank stops short of the right wall, a dashed red gap "
       "marked 4 mm short. Bottom: the plank fits tight, a thin solid green shaving curls off its end, with a tick.")

LW, RW = 125, 955  # inner faces of the walls


def plank(x1, x2, y, color=W):
    return rect(x1, y, x2 - x1, 70, color, MID, r=4) + line(x1 + 60, y + 35, x2 - 60, y + 35, DIM, HAIR)


def draw():
    b = rect(90, 240, LW - 90, 560, W, MID, fill=W) + rect(RW, 240, 990 - RW, 560, W, MID, fill=W)
    # The trap: cut to the number, came up short.
    y = 300
    b += plank(LW, 880, y)
    b += rect(892, y, RW - 12 - 892, 70, R, MID, True)
    b += label(RW - 15, y + 135, "4 mm short", R, anchor="end")
    b += cross(RW - 15 - text_width("4 MM SHORT", 30) - 60, y + 124, 46)
    # What works: cut proud, shave it home.
    y = 630
    b += plank(LW, RW, y)
    b += path(f"M{RW - 10} {y - 6} C{RW - 20} {y - 60} {RW - 110} {y - 80} {RW - 125} {y - 40} "
              f"C{RW - 135} {y - 10} {RW - 85} {y - 5} {RW - 85} {y - 35}", G, BOLD)
    b += label(RW - 190, y - 45, "2 mm long, trimmed", G, anchor="end")
    b += check(RW - 15 - text_width("TIGHT", 30) - 60, y + 124, 50)
    b += label(RW - 15, y + 135, "tight", G, anchor="end")
    return b
