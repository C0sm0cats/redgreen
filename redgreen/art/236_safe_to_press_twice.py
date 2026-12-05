"""Requests get retried, so an operation that charges money must give the same result when repeated."""
from redgreen.draw import *

TITLE = "Safe to press twice"
CAPTION = "The network repeats requests. Charges must not."
THEME = "engineering"
ALT = ("Two rows. In each, a pay button sends two requests to a server. Top: the server sends out two coins, one white "
       "and one dashed red. Bottom: the first request makes one solid green coin; the second ends at a green tick labelled already done.")


def row(y):
    b = circle(150, y, 58, W, MID)
    b += label(150, y + 11, "pay", W, bg=False)
    for dy in (-26, 26):
        b += arrow(222, y + dy, 395, y + dy, W, MID)
    b += rect(410, y - 85, 120, 170, W, MID, r=10)
    for k in (-40, 0, 40):
        b += line(435, y + k, 505, y + k, W, HAIR)
    b += arrow(550, y - 55, 690, y - 55, W, MID)
    b += arrow(550, y + 55, 690, y + 55, W, MID)
    return b


def coin(x, y, color, dash=False, fill=None):
    return circle(x, y, 40, color, BOLD if dash else MID, dash, fill)


def draw():
    # Top: every request charges.
    y = 340
    b = row(y)
    b += coin(750, y - 55, W, fill=W)
    b += coin(750, y + 55, R, dash=True)
    b += label(815, y + 11, "2 charges", R, anchor="start")
    # Bottom: the second request finds the first.
    y = 650
    b += row(y)
    b += coin(750, y - 55, G, fill=G)
    b += check(750, y + 55, 64, G, BOLD)
    b += label(815, y - 44, "1 charge", G, anchor="start")
    b += label(800, y + 145, "already done", G)
    return b
