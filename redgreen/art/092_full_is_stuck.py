"""Utilisation near 100% means queues explode; slack is what keeps things moving."""
from redgreen.draw import *

TITLE = "Full is stuck"
CAPTION = "A road at 100% capacity is a car park."
THEME = "work"
ALT = ("Two roads with cars seen from the side. Top: nine solid red cars packed bumper to bumper, labelled 100% full, "
       "0 km/h. Bottom: six solid green cars with gaps and motion lines between them, labelled 70% full, 60 km/h.")

CAR = 88


def car(x, y, color):
    """A car seen from the side, driving right, rear bumper at x, wheels on y."""
    cut = lambda cx: circle(cx, y - 13, 13, BG, 6, fill=color)
    return (poly([(x + 20, y - 46), (x + 32, y - 70), (x + 58, y - 70), (x + 70, y - 46)], color, MID, close=True, fill=color)
            + rect(x, y - 48, CAR, 30, color, MID, fill=color, r=12) + cut(x + 22) + cut(x + 66))


def road(y):
    return line(X0 + 4, y + 8, X1 - 4, y + 8, W, MID)


def draw():
    top, bottom = 440, 750
    # The trap: every metre of road is in use, so nothing moves.
    b = label(X0, 300, "100% full", R, anchor="start")
    b += label(X1, 300, "0 km/h", R, anchor="end")
    b += road(top)
    for i in range(9):
        b += car(86 + i * 101, top, R)
    # What works: the gaps are what lets it flow.
    b += label(X0, 610, "70% full", G, anchor="start")
    b += label(X1, 610, "60 km/h", G, anchor="end")
    b += road(bottom)
    for i in range(6):
        x = 140 + i * 152
        b += car(x, bottom, G)
        b += line(x - 50, bottom - 44, x - 20, bottom - 44, MUTE, HAIR)
        b += line(x - 58, bottom - 26, x - 20, bottom - 26, MUTE, HAIR)
    return b
