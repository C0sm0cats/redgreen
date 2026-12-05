"""Padding an order to reach free delivery usually costs more than the fee it avoids."""
from redgreen.draw import *

TITLE = "Free delivery from 50"
CAPTION = "Adding 12 to dodge a 4 delivery fee costs 8 more."
THEME = "money"
ALT = ("Two stacked bars against a grey line at 50 marked free from 50. Both start with the same white basket of 38, labelled basket. "
       "Left: a dashed red block of 12 filler on top reaches the line, pays 50. Right: a thin solid green block of "
       "4 delivery, pays 42.")

BASE, PX = 780, 9  # baseline, px per unit of money


def y(v):
    return BASE - v * PX


def draw():
    b = line(100, BASE, 980, BASE, W, MID)
    b += line(100, y(50), 980, y(50), MUTE, HAIR)
    b += label(980, y(50) - 24, "free from 50", MUTE, anchor="end")
    # The trap: twelve of things nobody needed, to save four.
    b += rect(170, y(38), 180, 38 * PX, W, MID)
    b += label(260, 620, "basket", MUTE)
    b += rect(170, y(50), 180, 12 * PX, R, MID, dash=True)
    b += label(370, y(44) + 11, "+12 filler", R, anchor="start")
    b += label(260, 838, "pays 50", R)
    # What works: the same basket, and the fee.
    b += rect(560, y(38), 180, 38 * PX, W, MID)
    b += label(650, 620, "basket", MUTE)
    b += rect(560, y(42), 180, 4 * PX, G, MID, fill=G)
    b += label(760, y(40) + 11, "+4 delivery", G, anchor="start")
    b += label(650, 838, "pays 42", G)
    return b
