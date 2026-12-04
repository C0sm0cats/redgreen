"""An apology with a 'but' in it is an argument; only the part after the but gets across."""
from redgreen.draw import *

TITLE = "Sorry stops at but"
CAPTION = "Everything after the but is the real message."
THEME = "life"
ALT = ("Two bridges between the same two cliffs. Top: one solid green span labelled sorry reaches across. "
       "Bottom: a white span stops halfway at a red mark labelled but, and its dashed red pieces fall away.")

L, RX = 250, 830  # inner edges of the two cliffs


def banks(y, depth):
    b = poly([(X0 + 10, y), (L, y), (L, y + depth)], W, MID)
    b += poly([(X1 - 10, y), (RX, y), (RX, y + depth)], W, MID)
    return b


def draw():
    top, low = 330, 600
    b = banks(top, 110) + banks(low, 230)
    # What works: one span, bank to bank.
    b += line(L, top, RX, top, G, BOLD)
    b += label(CX, top - 40, "sorry.", G)
    # The trap: it starts the same, then breaks at the but.
    mid = 540
    b += line(L, low, mid, low, W, BOLD)
    b += line(mid, low - 48, mid, low + 34, R, MID)
    b += line(mid + 40, low, RX - 10, low, DIM, HAIR)
    pieces = [(598, 640, 12), (676, 700, 34), (752, 778, 62)]
    for x, y, a in pieces:
        b += group(line(-38, 0, 38, 0, R, BOLD, dash=True), x, y, a)
    b += label(mid, low - 76, "but", R)
    b += label(L + 10, low - 40, "sorry", MUTE, anchor="start")
    return b
