"""Before building the big answer, ask what decision it feeds."""
from redgreen.draw import *

TITLE = "Ask what it is for"
CAPTION = "Two days on the report; they only needed one number."
THEME = "work"
ALT = ("Left: a thick stack of report pages drawn in dashed red, labelled 40 pages, 2 days. "
       "Right: a small card outlined in solid green with one number on it, 312, labelled 1 line, 10 min.")


def draw():
    # The trap: forty pages nobody asked for.
    x, y, w, h = 100, 335, 330, 390
    b = ""
    for k in range(4, 0, -1):
        b += rect(x + k * 22, y - k * 22, w, h, R, MID, True, fill=BG)
    b += rect(x, y, w, h, R, BOLD, True, fill=BG)
    for i in range(7):
        b += line(x + 45, y + 70 + i * 45, x + w - 45 - (90 if i % 3 == 2 else 0), y + 70 + i * 45, R, HAIR, True)
    b += label(x + w / 2 + 44, 805, "40 pages · 2 days", R)
    # What works: the one number they needed.
    cx, cy = 790, 500
    b += rect(cx - 130, cy - 85, 260, 170, G, BOLD, r=10)
    b += label(cx, cy + 30, "312", G, size=84, bg=False)
    b += label(cx, 805, "1 line · 10 min", G)
    b += check(cx, 680, 70)
    return b
