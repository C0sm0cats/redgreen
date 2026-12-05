"""A request crosses many services; only an id carried through all of them lets you join their logs."""
from redgreen.draw import *

TITLE = "One id through every log"
CAPTION = "Five services, one request, no way to join the logs."
THEME = "engineering"
ALT = ("Two rows of five log columns. Top: one line in each column is boxed in dashed red at a different height, "
       "with red question marks between columns. Bottom: one solid green line threads a boxed line in every column to a tick.")

COLS = tuple(100 + i * 170 for i in range(5))
CW, CH, LINES = 106, 200, 5


def column(x, y):
    b = rect(x, y, CW, CH, W, MID, r=6)
    for k in range(LINES):
        ly = y + 32 + k * 34
        b += line(x + 20, ly, x + 20 + (70 if k % 2 else 52), ly, MUTE, HAIR)
    return b


def ly(y, k):
    return y + 32 + k * 34


def question(x, y, color=R):
    d = (f"M{n(x - 12)} {n(y - 18)} C{n(x - 12)} {n(y - 36)} {n(x + 14)} {n(y - 37)} {n(x + 14)} {n(y - 18)} "
         f"C{n(x + 14)} {n(y - 4)} {n(x)} {n(y - 4)} {n(x)} {n(y + 10)}")
    return path(d, color, MID) + dot(x, y + 27, 6, color)


def draw():
    # Top: five logs, nothing joins them.
    y = 265
    b = ""
    picks = (1, 3, 0, 4, 2)
    for x, k in zip(COLS, picks):
        b += column(x, y)
        b += rect(x + 8, ly(y, k) - 14, CW - 16, 28, R, MID, dash=True)
    for i in range(4):
        b += question((COLS[i] + CW + COLS[i + 1]) / 2, y + CH / 2)
    b += label(COLS[0], y - 30, "5 logs, 5 guesses", R, anchor="start")
    # Bottom: the same request carries one id.
    y = 590
    picks = (1, 2, 1, 3, 2)
    pts = []
    for x, k in zip(COLS, picks):
        b += column(x, y)
        b += rect(x + 8, ly(y, k) - 14, CW - 16, 28, G, MID)
        pts += [(x + 8, ly(y, k)), (x + CW - 8, ly(y, k))]
    b += poly(pts, G, BOLD)
    b += check(950, ly(y, 2), 56, G, BOLD)
    b += label(COLS[0], y - 30, "id 7f3a", G, anchor="start")
    return b
