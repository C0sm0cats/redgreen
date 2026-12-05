"""Combination remedies often share an active ingredient: two of them can double the dose unseen."""
from redgreen.draw import *

TITLE = "Check the second box"
CAPTION = "Two remedies, one ingredient, twice the dose."
THEME = "health"
ALT = ("A grey daily limit line across the stage. Left: two medicine boxes stacked, a cold remedy and a painkiller, "
       "each marked 500 mg; the top box, dashed red, rises above the line, with a red cross. Right: one box under the line, a green tick.")

BW, BH, BASE, LIMIT = 200, 250, 790, 500


def box(x, y, color=W, dash=False):
    b = rect(x, y, BW, BH, color, MID, dash, fill=BG if dash else None)
    b += line(x, y + 46, x + BW, y + 46, color, HAIR, dash)
    return b + label(x + BW / 2, y + 160, "500 mg", W)


def draw():
    b = line(100, BASE, 980, BASE, MUTE, HAIR)
    b += line(100, LIMIT, 980, LIMIT, MUTE, HAIR)
    b += label(980, LIMIT - 24, "daily limit", MUTE, anchor="end")
    lx, rx = 180, 680
    # Left: the cold remedy on top of the painkiller.
    b += box(lx, BASE - BH)
    b += box(lx, BASE - 2 * BH, R, dash=True)
    b += cross(lx - 60, BASE - 1.5 * BH, 60, R, BOLD)
    b += label(lx + BW + 20, BASE - 1.5 * BH + 11, "cold remedy", MUTE, anchor="start")
    b += label(lx + BW + 20, BASE - 0.5 * BH + 11, "painkiller", MUTE, anchor="start")
    b += label(lx + BW / 2, BASE - 2 * BH - 30, "2 × the dose", R)
    # Right: one box.
    b += box(rx, BASE - BH, G)
    b += check(rx + BW + 70, BASE - BH / 2, 70, G, BOLD)
    b += label(rx + BW / 2, 836, "one of the two", G)
    return b
