"""Cooking time barely grows with the quantity, so a double batch buys a second meal almost free."""
from redgreen.draw import *

TITLE = "Cook twice as much"
CAPTION = "Eight portions take ten minutes longer than four."
THEME = "life"
ALT = ("Top: two separate pots, each under a dashed red clock arc of 40 minutes. Bottom: one bigger pot under a solid "
       "green clock arc of 50 minutes, and an arrow to four stacked white boxes of leftovers.")


def pot(x, base, w, h):
    b = rect(x - w / 2, base - h, w, h, W, MID, r=12)
    b += line(x - w / 2 - 30, base - h + 26, x - w / 2, base - h + 26, W, MID)
    b += line(x + w / 2, base - h + 26, x + w / 2 + 30, base - h + 26, W, MID)
    b += line(x - w / 2 - 10, base - h - 14, x + w / 2 + 10, base - h - 14, W, MID)
    return b + dot(x, base - h - 26, 10, W)


def clock(x, y, minutes, color, dash):
    b = circle(x, y, 46, DIM, HAIR)
    b += arc(x, y, 46, 0, minutes * 6, color, BOLD, dash)
    return b + line(x, y, x, y - 30, W, HAIR) + dot(x, y, 6, W)


def draw():
    # Top: two evenings, one pot each.
    base = 470
    b = ""
    for x in (200, 450):
        b += pot(x, base, 150, 100)
        b += clock(x, 268, 40, R, True)
    b += label(990, 395, "2 evenings · 80 min", R, anchor="end")
    # Bottom: one evening, one bigger pot, four boxes for later.
    base = 820
    b += pot(240, base, 220, 140)
    b += clock(240, 580, 50, G, False)
    b += arrow(380, 750, 450, 750, W, MID)
    for k in range(4):
        b += rect(475, base - 40 - k * 46, 130, 36, W, MID, fill=W, r=6)
    b += label(990, 730, "1 evening · 50 min", G, anchor="end")
    return b
