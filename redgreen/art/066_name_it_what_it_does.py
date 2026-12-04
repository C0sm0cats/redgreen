"""A name that says what a thing holds saves every future reader from opening it."""
from redgreen.draw import *

TITLE = "Name it what it does"
CAPTION = "A good name is a comment that never goes out of date."
THEME = "engineering"
ALT = ("Two shelves of three identical closed boxes. Top: dashed red tags read misc, new_2 and final_v3, and a "
       "figure stands puzzled beside a question mark. Bottom: solid green tags read invoices, receipts and "
       "payroll, and a figure points straight at one.")

BOX_X, BOX_W, BOX_H, GAP = 300, 200, 150, 44


def box(x, y, name, color, dash):
    """A closed box standing on a shelf at height `y`, with a name tag on its front."""
    top = y - BOX_H
    cx = x + BOX_W / 2
    return (rect(x, top, BOX_W, BOX_H, W, MID) + rect(x - 6, top - 34, BOX_W + 12, 34, W, MID)
            + rect(cx - 85, top + 44, 170, 62, color, MID, dash, r=6)
            + label(cx, top + 85, name, color, size=28, bg=False))


def shelf(y, names, color, dash):
    return line(X0 + 5, y, X1 - 5, y, W, MID) + "".join(
        box(BOX_X + i * (BOX_W + GAP), y, name, color, dash) for i, name in enumerate(names))


def question_mark(x, top, s):
    r = 0.26 * s
    hook = (x + r * 0.26, top + r * 1.97)
    return (arc(x, top + r, r, -80, 165, W, MID)
            + poly([hook, (x, hook[1] + 0.08 * s), (x, top + 0.72 * s)], W, MID) + dot(x, top + 0.94 * s, 7, W))


def draw():
    upper, lower = 480, 830
    # The trap: names that say nothing, so every box has to be opened.
    b = shelf(upper, ("misc", "new_2", "final_v3"), R, True)
    b += fig(160, upper, "think", 200, W) + question_mark(232, 240, 84)
    # What works: the name is the content.
    b += shelf(lower, ("invoices", "receipts", "payroll"), G, False)
    b += fig(150, lower, "point", 200, W)
    return b
