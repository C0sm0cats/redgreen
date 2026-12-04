"""A price in money is abstract; the same price in hours of work is not."""
from redgreen.draw import *

TITLE = "Price it in hours"
CAPTION = "That gadget costs thirty hours of your one life."
THEME = "money"
ALT = ("Top: a 450 dollar price tag, an arrow, then thirty small dashed red clocks in three rows. "
       "Bottom: a 45 dollar tag, an arrow, then three solid green clocks, labelled worth it.")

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
    # Expensive: thirty hours of someone's working life.
    b = tag(92, 375, "$450")
    b += arrow(278, 375, 336, 375, W, MID)
    for i in range(30):
        b += clock(CX0 + (i % 10) * STEP, 311 + (i // 10) * STEP, R, True)
    b += label(CX0 - CR, 524, "30 hours", R, anchor="start")
    # Cheap in hours: three.
    y = 688
    b += tag(92, y, "$45")
    b += arrow(278, y, 336, y, W, MID)
    for i in range(3):
        b += clock(CX0 + i * STEP, y, G, False)
    b += label(CX0 - CR, y + 92, "3 hours · worth it", G, anchor="start")
    return b
