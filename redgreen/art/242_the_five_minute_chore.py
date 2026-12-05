"""A small chore repeated every day adds up to more than the hours it takes to automate it."""
from redgreen.draw import *

TITLE = "The five-minute chore"
CAPTION = "Twenty hours a year, or a two-hour script once."
THEME = "work"
ALT = ("A bar chart on one baseline. A single white dot labelled 5 min, 1 day. A tall column of twenty stacked dashed red "
       "slices labelled 20 h a year, 240 days. A short solid green block labelled script, 2 h, done once.")


def draw():
    base = 780
    b = line(100, base, 980, base, MUTE, HAIR)
    # One day.
    b += dot(190, base - 16, 9, W)
    b += label(190, base - 52, "5 min", W)
    b += label(190, base + 50, "1 day", MUTE)
    # Red: twenty hours of slices.
    step = 26
    for i in range(20):
        y = base - 16 - i * step
        b += line(380, y, 600, y, R, BOLD, dash=True)
    b += label(490, base - 16 - 19 * step - 44, "20 h a year", R)
    b += label(490, base + 50, "240 days", MUTE)
    # Green: two hours once.
    b += rect(730, base - 2 * step - 10, 220, 2 * step, G, MID, fill=G)
    b += label(840, base - 2 * step - 52, "script · 2 h", G)
    b += label(840, base + 50, "once", MUTE)
    return b
