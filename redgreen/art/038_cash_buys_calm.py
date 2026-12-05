"""A cash buffer does not prevent bad luck; it changes what bad luck costs."""
from redgreen.draw import *

TITLE = "Cash buys calm"
CAPTION = "Three months of expenses turns a crisis into an errand."
THEME = "money"
ALT = ("A road with the same hole twice. Above: a figure slumps at the bottom of a deep hole, after a dashed red "
       "path that runs along the road and drops into it. Below: the hole is filled level with a solid green block, and a figure walks across it.")

HL, HR, DEPTH = 450, 630, 130


def road(y, depth=DEPTH):
    return poly([(X0 + 10, y), (HL, y), (HL, y + depth), (HR, y + depth), (HR, y), (X1 - 10, y)], W, MID)


def draw():
    # The trap: no buffer, so the bill swallows you.
    y = 300
    b = road(y, 190)
    b += fig(CX + 30, y + 186, "slump", 150)
    # One continuous dashed path (road, then the drop), so the dash pattern never doubles up.
    ex, ey, qx, qy = CX - 35, y + 120, 540, y - 60
    b += path(f"M130 {y - 60} L360 {y - 60} Q{qx} {qy} {ex} {ey}", R, BOLD, dash=True)
    b += arrow(ex + (qx - ex) * 0.05, ey + (qy - ey) * 0.05, ex, ey, R, BOLD)
    b += label(HL - 30, y + 95, "surprise bill", MUTE, anchor="end")
    b += label(HR + 30, y + 95, "0 saved", R, anchor="start")
    # What works: the same hole, already filled.
    y = 710
    b += road(y)
    b += rect(HL + 12, y + 8, HR - HL - 24, DEPTH - 20, G, MID, fill=G)
    b += fig(CX + 10, y - 4, "walk", 170)
    b += label(HL - 30, y + 60, "same bill", MUTE, anchor="end")
    b += label(HR + 30, y + 60, "3 months saved", G, anchor="start")
    return b
