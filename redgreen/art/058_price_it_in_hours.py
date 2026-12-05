"""A price in money is abstract; the same price in hours of work is not."""
from redgreen.draw import *

TITLE = "Price it in hours"
CAPTION = "At $15 an hour, that gadget is most of a working week."
THEME = "money"
ALT = ("Top: a 450 dollar price tag, an arrow, then a dashed red payment card, labelled 1 tap. "
       "Bottom: the same 450 dollar tag, an arrow, then thirty solid green clocks in three rows, "
       "labelled 30 hours of work.")

STEP, CR = 64, 23
CX0 = 382


def tag(x, y, price):
    """A price tag, hole on the left, vertical centre on y."""
    w, h = 170, 84
    body = [(x, y), (x + 36, y - h / 2), (x + w, y - h / 2), (x + w, y + h / 2), (x + 36, y + h / 2)]
    return (poly(body, W, MID, close=True, fill=W) + dot(x + 34, y, 8, BG)
            + label(x + 104, y + 11, price, BG, bg=False))


def clock(x, y, color, dash):
    if dash:
        face = circle(x, y, CR, color, HAIR, dash=True)
        hands = poly([(x, y - 13), (x, y), (x + 10, y)], color, HAIR)
    else:
        face = dot(x, y, CR + 2, color)
        hands = poly([(x, y - 13), (x, y), (x + 10, y)], BG, HAIR)
    return face + hands


def draw():
    # Seen in money: one tap and it is gone.
    y = 330
    b = tag(92, y, "$450")
    b += arrow(278, y, 336, y, W, MID)
    b += rect(382, y - 62, 200, 124, R, MID, dash=True, r=12)
    b += line(382 + 22, y - 24, 382 + 178, y - 24, R, HAIR)
    b += rect(406, y + 4, 44, 32, R, HAIR, fill=R, r=4)
    b += label(382, y + 120, "1 tap", R, anchor="start")
    # Seen in hours: thirty of them.
    y = 650
    b += tag(92, y, "$450")
    b += arrow(278, y, 336, y, W, MID)
    for i in range(30):
        b += clock(CX0 + (i % 10) * STEP, y - STEP + (i // 10) * STEP, G, False)
    b += label(CX0 - CR, y + 150, "30 hours of work", G, anchor="start")
    return b
