"""Skimming the structure first gives each later detail somewhere to attach; without it, details slide off."""
from redgreen.draw import *

TITLE = "Read the headings first"
CAPTION = "A fact sticks when there is a heading to hang it on."
THEME = "learning"
ALT = ("Top: a grey ghost rail with four ghost hooks; twelve dashed red circles fall past it and pile on the floor. "
       "Bottom: a white rail with four solid green hooks, each holding a string of three white circles.")

HOOKS = (220, 420, 620, 820)
LEFT, RIGHT = 110, 930


def hook(x, y, color, w):
    """A hook hanging from a rail at (x, y), its cup opening up on the left."""
    b = line(x, y, x, y + 40, color, w)
    b += arc(x - 22, y + 40, 22, 90, 270, color, w)
    return b + line(x - 44, y + 40, x - 44, y + 26, color, w)


def draw():
    # Top: no headings, the facts slide to the floor.
    rail, floor = 260, 470
    b = line(LEFT, rail, RIGHT, rail, DIM, HAIR)
    for x in HOOKS:
        b += hook(x, rail, DIM, HAIR)
    falling = [(300, 345), (560, 380), (760, 330)]
    pile = [(180, 452), (226, 452), (203, 414), (380, 452), (520, 452), (566, 452), (543, 414),
            (700, 452), (860, 452)]
    for x, y in falling + pile:
        b += circle(x, y, 18, R, MID, dash=True)
    b += line(LEFT, floor + 8, RIGHT, floor + 8, W, MID)
    b += label(LEFT, floor + 58, "12 facts, loose", R, anchor="start")
    # Bottom: four headings, three facts on each.
    rail = 610
    b += line(LEFT, rail, RIGHT, rail, W, MID)
    for x in HOOKS:
        b += hook(x, rail, G, BOLD)
        cx = x - 22
        b += line(cx, rail + 62, cx, rail + 190, W, HAIR)
        for k in range(3):
            b += dot(cx, rail + 92 + k * 44, 19, W)
    b += label(RIGHT, 838, "4 headings", G, anchor="end")
    return b
