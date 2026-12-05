"""Every extra approval adds waiting time without adding anything to the work."""
from redgreen.draw import *

TITLE = "Four signatures deep"
CAPTION = "Each signature adds a day. None changes a word."
THEME = "work"
ALT = ("Top: a document passes four gates in a row; a dashed red wait of "
       "1 d leads to each, 4 d in total, and each document is signed at its gate. Bottom: one signed gate on a solid green line, 1 d.")


def gate(x, y):
    return line(x, y - 90, x, y + 90, W, BOLD) + line(x - 22, y - 90, x + 22, y - 90, W, MID)


def doc(x, y, signed=False):
    b = rect(x - 17, y - 25, 34, 50, W, MID)
    if signed:
        b += poly([(x - 9, y + 12), (x - 3, y), (x + 2, y + 10), (x + 9, y - 2)], W, HAIR)
    return b


def prev_x(gx, gates):
    i = gates.index(gx)
    return 155 if i == 0 else gates[i - 1] + 35


def draw():
    b = ""
    y1 = 380
    gates = [330, 540, 750, 960]
    b += doc(120, y1)
    for gx in gates:
        b += line(prev_x(gx, gates), y1, gx - 70, y1, R, BOLD, dash=True)
        b += doc(gx - 40, y1, signed=True)
        b += gate(gx, y1)
        b += label((gx - 70 + prev_x(gx, gates)) / 2, y1 + 60, "1 d", R)
    b += dim(155, 262, 960, 262, R, MID, dash=True)
    b += label(557, 236, "4 d waiting", R)
    # One gate.
    y2 = 700
    b += doc(120, y2)
    b += line(155, y2, 440, y2, G, BOLD)
    b += doc(470, y2, signed=True)
    b += gate(510, y2)
    b += arrow(545, y2, 960, y2, G, BOLD)
    b += label(300, y2 + 60, "1 d", G)
    return b
