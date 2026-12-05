"""When the most senior person speaks first, everyone else anchors on that view and stops adding their own."""
from redgreen.draw import *

TITLE = "Junior speaks first"
CAPTION = "Once the boss speaks, the room adds footnotes."
THEME = "teams"
ALT = ("Two rows of four people from shortest to tallest. Top: the tallest speaks first in a big white bubble; "
       "the others have small dashed red bubbles; a grey arrow runs right to left. Bottom: the shortest speaks first and all four have full solid green bubbles.")

XS = [170, 330, 490, 650]
HS = [100, 115, 130, 145]


def bubble(x, top, w, h, color, dash=False, lines=2):
    b = rect(x - w / 2, top, w, h, color, MID, dash, r=14)
    b += poly([(x - 12, top + h), (x, top + h + 18), (x + 12, top + h)], color, MID, dash)
    for i in range(lines):
        b += line(x - w / 2 + 22, top + 24 + i * 22, x + w / 2 - 22 - i * 30, top + 24 + i * 22, W, HAIR)
    return b


def row(feet, boss_first):
    b = ""
    for i, (x, h) in enumerate(zip(XS, HS)):
        b += fig(x, feet, "stand", h)
        head_top = feet - h
        if boss_first:
            if i == 3:
                b += bubble(x, head_top - 110, 170, 82, W)
            else:
                b += rect(x - 40, head_top - 70, 80, 44, R, MID, dash=True, r=12)
        else:
            b += bubble(x, head_top - 104, 136, 78, G)
    return b


def draw():
    b = row(480, True)
    b += arrow(670, 504, 150, 504, MUTE, HAIR)
    b += label(990, 420, "boss first", R, anchor="end")
    b += label(990, 468, "1 idea", MUTE, anchor="end")
    b += row(800, False)
    b += arrow(150, 824, 670, 824, MUTE, HAIR)
    b += label(990, 740, "junior first", G, anchor="end")
    b += label(990, 788, "4 ideas", MUTE, anchor="end")
    return b
