"""A system that works for ten users has only been tested for ten users."""
from redgreen.draw import *

TITLE = "Load it before launch"
CAPTION = "Ten users is a demo. Ten thousand is a new program."
THEME = "engineering"
ALT = ("Two bridges on two piers. Top: a crowd of nine walks onto the span on launch day and it sags into a dashed red "
       "break. Bottom: the span carries a row of test weights labelled 10,000 simulated first and stays level, with a green tick.")

L, RX = 140, 940


def piers(y):
    return line(L, y, L, y + 110, W, BOLD) + line(RX, y, RX, y + 110, W, BOLD)


def draw():
    # Top: real users find the limit on launch day.
    y, drop = 310, 120
    mid = (L + RX) / 2
    b = piers(y)
    b += line(L, y, mid - 34, y + drop, R, BOLD, dash=True) + line(mid + 34, y + drop, RX, y, R, BOLD, dash=True)
    for x in (190, 250, 310, 370, 430, 630, 700, 770, 840):
        t = (x - L) / (mid - 34 - L) if x < mid else (RX - x) / (RX - mid - 34)
        b += fig(x, y + drop * t, "walk", 90)
    b += cross(mid, y + drop + 50, 50, R, BOLD)
    b += label(RX, y + 170, "launch day: 10,000", R, anchor="end")
    # Bottom: test weights first.
    y = 710
    b += piers(y)
    b += line(L, y, RX, y, G, BOLD)
    for i in range(8):
        x = 220 + i * 90
        b += rect(x, y - 66, 60, 56, W, MID, fill=W)
    b += check(880, y - 124, 60, G, BOLD)
    b += label(mid, y + 70, "10,000 simulated first", G)
    return b
