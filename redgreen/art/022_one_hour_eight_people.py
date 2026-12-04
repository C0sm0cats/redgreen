"""A meeting's cost is its length times the number of people in the room."""
from redgreen.draw import *

TITLE = "One hour, eight people"
CAPTION = "That meeting cost a working day. Was it worth one?"
THEME = "work"
ALT = ("Two rows of hour blocks. Eight white figures, each above a dashed red one-hour block: eight hours. "
       "Below, two figures above two grey hour slots each a quarter filled in solid green, then six empty grey slots.")

STEP, BW, BH, H = 115, 84, 70, 135
XS = [140 + STEP * i for i in range(8)]


def draw():
    b = ""
    # One hour, eight people.
    for x in XS:
        b += fig(x, 345, "stand", H, W)
        b += rect(x - BW / 2, 365, BW, BH, R, MID, dash=True)
    b += label(XS[0] - BW / 2, 490, "8 people × 1 h = 8 h", R, anchor="start")
    # Fifteen minutes, two people; the rest of the day stays empty.
    for i, x in enumerate(XS):
        b += rect(x - BW / 2, 700, BW, BH, DIM, HAIR)
        if i < 2:
            b += fig(x, 680, "stand", H, W)
            b += rect(x - BW / 2, 700, BW / 4, BH, G, MID, fill=G)
    b += label(XS[0] - BW / 2, 830, "2 × 15 min = 30 min", G, anchor="start")
    return b
