"""A meeting that ends without an owner and a date simply happens again."""
from redgreen.draw import *

TITLE = "End with a name"
CAPTION = "No name at the end, same meeting next week."
THEME = "work"
ALT = ("Top: the same meeting table drawn four times along a weekly line, joined by dashed red loops. "
       "Bottom: one meeting table, then a solid green arrow to one figure standing by a green flag, labelled Ana, Friday.")


def table(x, y):
    b = rect(x - 70, y - 34, 140, 68, W, MID, r=12)
    for dx in (-40, 0, 40):
        b += dot(x + dx, y - 62, 11, W) + dot(x + dx, y + 62, 11, W)
    return b


def draw():
    # Top: four weeks, same table.
    y = 360
    xs = (190, 410, 630, 850)
    b = ""
    for i, x in enumerate(xs):
        b += table(x, y)
        if i:
            b += arrow(xs[i - 1] + 40, y - 92, x - 40, y - 92, R, MID, dash=True, bend=-22)
    b += label(520, y + 130, "week 4, same table", R)
    # Bottom: one meeting, one owner, one date.
    y = 690
    b += table(190, y)
    b += arrow(300, y, 520, y, G, BOLD)
    b += fig(600, 820, "stand", 210)
    b += flag(680, 820, 230, G)
    b += label(880, 770, "Ana · Friday", G)
    return b
