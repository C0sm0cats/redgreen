"""Free trials make their money from the people who forget to cancel."""
from redgreen.draw import *

TITLE = "Free until day thirty"
CAPTION = "The free month is priced on who forgets day thirty."
THEME = "money"
ALT = ("A month calendar of 31 days, days 1 to 29 in thin grey. Day 30 is outlined in solid green with a bell and a "
       "tick: the day to cancel. Day 31, next to it, is outlined in dashed red with a cross: the first charge.")

LEFT, TOP, CW, CH = 100, 225, 125, 108


def cell(i):
    return LEFT + (i % 7) * CW, TOP + (i // 7) * CH


def bell(cx, cy):
    b = path(f"M{cx - 24} {cy + 16} C{cx - 18} {cy + 6} {cx - 20} {cy - 24} {cx} {cy - 24} "
             f"C{cx + 20} {cy - 24} {cx + 18} {cy + 6} {cx + 24} {cy + 16} Z", G, MID)
    return b + dot(cx, cy + 25, 6, G) + line(cx, cy - 24, cx, cy - 30, G, MID)


def draw():
    b = ""
    for i in range(31):
        if i < 29:
            x, y = cell(i)
            b += rect(x + 6, y + 6, CW - 12, CH - 12, MUTE, HAIR)
    b += label(cell(0)[0] + 18, cell(0)[1] + 44, "1", MUTE, anchor="start")
    # what works: a reminder before the trial ends
    x, y = cell(29)
    b += rect(x + 10, y + 10, CW - 20, CH - 20, G, BOLD)
    b += bell(x + 42, y + 58) + check(x + 86, y + 56, 30, G, MID)
    b += label(x + CW / 2, y + CH + 50, "30 · cancel", G)
    # the trap: the first charge lands on day 31
    x, y = cell(30)
    b += rect(x + 10, y + 10, CW - 20, CH - 20, R, BOLD, dash=True)
    b += cross(x + CW / 2, y + CH / 2, 44, R)
    b += label(x + CW + 30, y + CH / 2 + 10, "31 · charged 9.99", R, anchor="start")
    return b
