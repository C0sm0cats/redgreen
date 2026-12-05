"""A percentage loss and the same percentage gain do not cancel: the gain is taken from a smaller base."""
from redgreen.draw import *

TITLE = "Down half, up half"
CAPTION = "Minus 50%, then plus 50%, leaves you at 75."
THEME = "thinking"
ALT = ("Three bars: 100, then 50 after minus 50%, then a solid green 75 after plus 50%. A dashed red line at the "
       "height of 100 is labelled back to 100?, and a dashed red outline marks the missing top of the last bar.")

BASE, PX = 780, 4.6


def y(v):
    return BASE - v * PX


def draw():
    b = line(100, BASE, 980, BASE, W, MID)
    b += rect(150, y(100), 150, 100 * PX, W, MID)
    b += rect(430, y(50), 150, 50 * PX, W, MID)
    b += label(225, y(100) - 28, "100", W)
    b += label(505, y(50) - 28, "50", W)
    b += label(365, 838, "−50%", MUTE)
    b += label(645, 838, "+50%", MUTE)
    # The trap: expecting the same percentage to undo the drop.
    b += line(300, y(100), 960, y(100), R, MID, dash=True)
    b += label(960, y(100) - 28, "back to 100?", R, anchor="end")
    b += rect(710, y(100), 150, 25 * PX, R, MID, dash=True)
    # What works: half of fifty is twenty-five.
    b += rect(710, y(75), 150, 75 * PX, G, MID, fill=G)
    b += label(880, y(75) + 22, "75", G, anchor="start")
    return b
