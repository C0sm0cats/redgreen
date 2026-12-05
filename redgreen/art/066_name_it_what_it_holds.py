"""A name that says what a thing holds saves every future reader from opening it."""
from redgreen.draw import *

TITLE = "Name it what it holds"
CAPTION = "A vague name gets opened every single time."
THEME = "engineering"
ALT = ("Two shelves of three identical boxes. Top: dashed red tags read misc, new_2 and final_v3, lids "
       "lifted, and a figure stands puzzled. Bottom: solid green tags read invoices, receipts and "
       "payroll, lids shut, and a figure points straight at one.")

BOX_X, BOX_W, BOX_H, GAP = 300, 200, 150, 44


def box(x, y, name, color, dash, opened=False):
    """A box standing on a shelf at height `y`, with a name tag on its front; `opened` lifts its lid."""
    top = y - BOX_H
    cx = x + BOX_W / 2
    lid = (group(rect(-96, -17, 192, 34, W, MID), cx + 6, top - 48, rotate=-14) if opened
           else rect(x - 6, top - 34, BOX_W + 12, 34, W, MID))
    return (rect(x, top, BOX_W, BOX_H, W, MID) + lid
            + rect(cx - 85, top + 44, 170, 62, color, MID, dash, r=6)
            + label(cx, top + 85, name, color, size=28, bg=False))


def shelf(y, names, color, dash):
    return line(X0 + 5, y, X1 - 5, y, W, MID) + "".join(
        box(BOX_X + i * (BOX_W + GAP), y, name, color, dash, opened=dash) for i, name in enumerate(names))


def draw():
    upper, lower = 450, 770
    right = BOX_X + 3 * BOX_W + 2 * GAP
    # The trap: names that say nothing, so every box has to be opened.
    b = shelf(upper, ("misc", "new_2", "final_v3"), R, True)
    b += fig(160, upper, "think", 200, W)
    b += label(right, upper + 52, "3 opened", R, anchor="end")
    # What works: the name is the content.
    b += shelf(lower, ("invoices", "receipts", "payroll"), G, False)
    b += fig(150, lower, "point", 200, W)
    b += label(right, lower + 52, "0 opened", G, anchor="end")
    return b
