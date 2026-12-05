"""Splitting a person across teams leaves every team with a fraction and the person with the switching."""
from redgreen.draw import *

TITLE = "One person, three teams"
CAPTION = "Three teams each get less than a third of a person."
THEME = "teams"
ALT = ("Left: one person tied by three dashed red lines to three small team boxes, labelled under a "
       "third each. Right: one person standing entirely inside a single solid green team box.")


def draw():
    b = line(CX - 20, 250, CX - 20, 800, DIM, HAIR)
    # The trap: one person, three pulls.
    boxes = [(90, 290), (220, 290), (350, 290)]
    bw, bh = 110, 90
    for x, y in boxes:
        b += rect(x, y, bw, bh, W, MID)
    px, py, h = 270, 760, 230
    b += label(275, 262, "3 teams", MUTE)
    b += fig(px, py, "stand", h)
    tx, ty = joints(px, py, "stand", h)["top"]
    for x, y in boxes:
        b += line(tx, ty - 14, x + bw / 2, y + bh + 14, R, MID, dash=True)
    b += label(px, py + 66, "under a third each", R)
    # What works: one person, one team.
    gx, gy, gw, gh = 610, 290, 340, 480
    b += rect(gx, gy, gw, gh, G, BOLD)
    b += label(gx + gw / 2, 262, "1 team", MUTE)
    b += fig(gx + gw / 2, gy + gh - 8, "stand", 250)
    b += label(gx + gw / 2, gy + gh + 56, "all of one", G)
    return b
