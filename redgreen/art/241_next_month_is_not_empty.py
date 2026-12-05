"""A week far ahead looks empty only because its routine has not been written in yet."""
from redgreen.draw import *

TITLE = "Next month is not empty"
CAPTION = "It only looks free because nothing is written there yet."
THEME = "life"
ALT = ("Three week frames. This week: four white blocks, one slot free. In four weeks, twice: the same four "
       "blocks as grey ghosts. One gets three dashed red yeses spilling over the top; the other one solid green yes that fits.")

FH, GAP, SLOTS = 410, 12, 5
TOP, BOT = 380, 790
SH = (FH - (SLOTS + 1) * GAP) / SLOTS


def slot(i):
    """Top y of slot i, counted from the bottom."""
    return BOT - GAP - SH - i * (SH + GAP)


def week(x, w=230):
    return rect(x, TOP, w, FH, W, MID)


def draw():
    w = 230
    xs = (125, 425, 725)
    b = ""
    for x in xs:
        b += week(x, w)
    # This week: four slots taken, one free.
    for i in range(4):
        b += rect(xs[0] + 16, slot(i), w - 32, SH, W, MID, fill=W)
    # Weeks ahead: the same routine, not written yet.
    for x in xs[1:]:
        for i in range(4):
            b += rect(x + 16, slot(i), w - 32, SH, DIM, HAIR)
    # Red: three yeses, one fits, two spill over.
    for i in range(4, 7):
        b += rect(xs[1] + 16, slot(i), w - 32, SH, R, MID, dash=True)
    # Green: one yes, the free slot.
    b += rect(xs[2] + 16, slot(4), w - 32, SH, G, MID, fill=G)
    b += label(xs[1] - 30, slot(6) + SH - 4, "3 yeses", R, anchor="end")
    b += label(xs[2] + w / 2, TOP - 40, "1 yes", G)
    for x, t in zip(xs, ("this week", "in 4 weeks", "in 4 weeks")):
        b += label(x + w / 2, 838, t, MUTE)
    return b
