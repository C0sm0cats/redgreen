"""Inspiration rewards routine: ideas arrive while working, not while waiting."""
from redgreen.draw import *

TITLE = "The muse keeps hours"
CAPTION = "Ideas visit the people who are already at the desk."
THEME = "creativity"
ALT = ("Two rows of ten day cells. Top: a green tick in every cell and three green sparks landing on ticked days. "
       "Bottom: ten empty cells and a dashed red lightning bolt striking the one cell that holds a white tick.")

CELL, GAP, LEFT = 78, 12, 85


def cx(i):
    return LEFT + i * (CELL + GAP) + CELL / 2


def cells(y):
    return "".join(rect(LEFT + i * (CELL + GAP), y, CELL, CELL, MUTE, HAIR, r=6) for i in range(10))


def spark(x, y, s=28, color=G):
    b = ""
    for dx, dy in ((1, 0), (0, 1), (0.7, 0.7), (0.7, -0.7)):
        b += line(x - s * dx, y - s * dy, x + s * dx, y + s * dy, color, MID)
    return b


def bolt(x, tip):
    """A lightning bolt outline whose point lands on (x, tip)."""
    k = 1.25
    pts = [(20, -170), (78, -170), (44, -104), (70, -104), (0, 0), (18, -78), (-10, -78)]
    pts = [(x + k * dx, tip + k * dy) for dx, dy in pts]
    return poly(pts, R, MID, dash=True, close=True)


def draw():
    # What works: at the desk every day; some days an idea lands.
    top = 330
    b = cells(top)
    for i in range(10):
        b += check(cx(i), top + CELL / 2, 40, G, MID)
    for i in (2, 5, 8):
        b += spark(cx(i), top - 58)
    b += label(LEFT, top + CELL + 52, "every day", G, anchor="start")
    # The trap: wait for the bolt, and work only on the day it strikes.
    low = 700
    b += cells(low)
    x = cx(6)
    b += bolt(x, low - 8)
    b += rect(x - CELL / 2, low, CELL, CELL, W, MID, r=6) + check(x, low + CELL / 2, 40, W, MID)
    b += label(LEFT, low + CELL + 52, "waiting for it", R, anchor="start")
    return b
