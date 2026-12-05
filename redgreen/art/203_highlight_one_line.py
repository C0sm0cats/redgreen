"""Highlighting everything marks nothing; the one line worth keeping only stands out alone."""
from redgreen.draw import *

TITLE = "Highlight one line"
CAPTION = "A fully highlighted page has nothing marked."
THEME = "learning"
ALT = ("Two pages of nine text lines. Left: every line is boxed in dashed red, labelled 9 of 9. "
       "Right: only the fifth line sits on a solid green bar, labelled 1 of 9.")


def page(x, y=250):
    b = rect(x, y, 330, 520, W, MID, r=8)
    return b, [y + 64 + 52 * i for i in range(9)]


def draw():
    # The trap: everything marked.
    b, rows = page(130)
    for i, ly in enumerate(rows):
        b += rect(160, ly - 17, 270, 34, R, MID, dash=True, r=4)
        b += line(180, ly, 180 + (230 if i % 3 else 190), ly, W, MID)
    b += label(295, 820, "9 of 9", R)
    # What works: one line, and it shows.
    p, rows = page(620)
    b += p
    for i, ly in enumerate(rows):
        if i == 4:
            b += rect(650, ly - 17, 270, 34, G, MID, fill=G, r=4)
            b += line(670, ly, 900, ly, BG, MID)
        else:
            b += line(670, ly, 670 + (230 if i % 3 else 190), ly, W, MID)
    b += label(785, 820, "1 of 9", G)
    return b
