"""A cash buffer does not prevent bad luck; it changes what bad luck costs."""
from redgreen.draw import *

TITLE = "Cash buys calm"
CAPTION = "Three months of expenses turns a crisis into an errand."
THEME = "money"
ALT = ("A road with the same hole twice. Above: a figure has fallen into the hole, arms up, after a dashed red "
       "path that runs along the road and drops into it. Below: the hole is filled level with a solid green block, and a figure walks across it.")

HL, HR, DEPTH = 450, 630, 130


def road(y):
    return (poly([(X0 + 10, y), (HL, y), (HL, y + DEPTH), (HR, y + DEPTH), (HR, y), (X1 - 10, y)], W, MID))


def draw():
    # The trap: no buffer, so the bill swallows you.
    y = 330
    b = road(y)
    b += fig(CX + 10, y + DEPTH - 4, "hang", 150)
    b += line(130, y - 40, 340, y - 40, R, BOLD, dash=True)
    b += arrow(340, y - 40, CX - 40, y + 70, R, BOLD, dash=True, bend=-28)
    b += label(HL - 30, y + 60, "surprise bill", MUTE, anchor="end")
    b += label(HR + 30, y + 60, "0 saved", R, anchor="start")
    # What works: the same hole, already filled.
    y = 710
    b += road(y)
    b += rect(HL + 12, y + 8, HR - HL - 24, DEPTH - 20, G, MID, fill=G)
    b += fig(CX + 10, y - 4, "walk", 170)
    b += label(HL - 30, y + 60, "same bill", MUTE, anchor="end")
    b += label(HR + 30, y + 60, "3 months saved", G, anchor="start")
    return b
